#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Sogand Beauty (Gloss Dream) — Isolated Production Ubuntu Installer & Upgrader
# Project Standard: sogand-beauty (/opt/sogand-beauty)
# Zero interference with sibling projects, ports, Nginx vhosts, or Docker stacks.
# ==============================================================================

DEFAULT_INSTALL_DIR="/opt/sogand-beauty"
DEFAULT_REPO_URL="https://github.com/AbolfazlTafakori/sogand-beauty.git"
DEFAULT_BRANCH="main"
DEFAULT_PORT="4000"
PROJECT_NAME="sogand-beauty"

INSTALL_DIR="$DEFAULT_INSTALL_DIR"
REPO_URL="$DEFAULT_REPO_URL"
BRANCH="$DEFAULT_BRANCH"
REQ_PORT=""
DOMAIN=""
SSL_MODE="auto"
SSL_EMAIL=""
FORCE_SSL=false
NO_NGINX=false
ADMIN_PASS=""
SMS_PROVIDER_ARG=""
PAYMENT_PROVIDER_ARG=""
NO_BACKUP_CRON=false
UNATTENDED=false

# Colors
PINK='\033[38;5;205m'
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

log_info()  { echo -e "${CYAN}ℹ${NC} $*"; }
log_ok()    { echo -e "${GREEN}✔${NC} $*"; }
log_warn()  { echo -e "${YELLOW}⚠${NC} $*"; }
log_err()   { echo -e "${RED}✖${NC} $*" >&2; }
die()       { log_err "$*"; exit 1; }

show_help() {
  cat <<'EOF'
Sogand Beauty (Gloss Dream) — Isolated Ubuntu Production Installer

Usage:
  sudo bash install.sh [OPTIONS]
  bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh) [OPTIONS]

Options:
  --dir <path>             Isolated install directory (default: /opt/sogand-beauty)
  --repo <url>             Git repository URL (default: https://github.com/AbolfazlTafakori/sogand-beauty.git)
  --branch <branch>        Git branch to deploy (default: main)
  --port <port>            Loopback host port for app (default: 4000 or next free port)
  --domain <domain>        Domain name for isolated Nginx vhost & SSL (e.g. beauty.example.com)
  --ssl                    Enable Let's Encrypt Certbot SSL when domain is set (default with --domain)
  --no-ssl                 Configure HTTP-only Nginx without Certbot SSL
  --ssl-email <email>      Email for Let's Encrypt renewal notices
  --force-ssl              Run Certbot even if DNS IPv4 differs from server IPv4 (e.g. proxy)
  --no-nginx               Skip Nginx/Certbot configuration (use your own reverse proxy)
  --admin-pass <password>  Initial password for Owner (director.sogand); strong 16-char auto-generated if omitted
  --sms <provider>         SMS provider: console | kavenegar | smsir
  --payment <provider>     Payment provider: mock | zarinpal | zibal
  --no-backup-cron         Skip nightly /etc/cron.d/sogand-beauty backup schedule
  -y, --yes                Non-interactive unattended mode with secure defaults
  -h, --help               Show this help message and exit

Examples:
  sudo bash install.sh --domain sogand-beauty.ir --ssl-email admin@sogand-beauty.ir -y
  sudo bash install.sh --port 4010 --no-nginx --sms kavenegar --payment zarinpal -y
EOF
}

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --dir)          INSTALL_DIR="${2:?Missing value for --dir}"; shift 2 ;;
      --repo)         REPO_URL="${2:?Missing value for --repo}"; shift 2 ;;
      --branch)       BRANCH="${2:?Missing value for --branch}"; shift 2 ;;
      --port)         REQ_PORT="${2:?Missing value for --port}"; shift 2 ;;
      --domain)       DOMAIN="${2:?Missing value for --domain}"; shift 2 ;;
      --ssl)          SSL_MODE="yes"; shift ;;
      --no-ssl)       SSL_MODE="no"; shift ;;
      --ssl-email)    SSL_EMAIL="${2:?Missing value for --ssl-email}"; shift 2 ;;
      --force-ssl)    FORCE_SSL=true; shift ;;
      --no-nginx)     NO_NGINX=true; shift ;;
      --admin-pass)   ADMIN_PASS="${2:?Missing value for --admin-pass}"; shift 2 ;;
      --sms)          SMS_PROVIDER_ARG="${2:?Missing value for --sms}"; shift 2 ;;
      --payment)      PAYMENT_PROVIDER_ARG="${2:?Missing value for --payment}"; shift 2 ;;
      --no-backup-cron) NO_BACKUP_CRON=true; shift ;;
      -y|--yes)       UNATTENDED=true; shift ;;
      -h|--help)      show_help; exit 0 ;;
      *)              die "Unknown argument: $1 (use --help for usage)" ;;
    esac
  done
}

sanitize_domain() {
  local raw="${1:-}"
  raw="${raw#http://}"
  raw="${raw#https://}"
  raw="${raw%%/*}"
  raw="$(echo "$raw" | tr -d '[:space:]' | tr '[:upper:]' '[:lower:]')"
  echo "$raw"
}

read_input() {
  local prompt="$1"
  local var_name="$2"
  local default_val="${3:-}"
  local input=""
  if [[ -t 0 ]]; then
    read -r -p "$prompt" input || true
  elif [[ -e /dev/tty ]]; then
    read -r -p "$prompt" input </dev/tty || true
  fi
  input="${input:-$default_val}"
  printf -v "$var_name" '%s' "$input"
}

upsert_env() {
  local file="$1"
  local key="$2"
  local val="$3"
  local escaped
  escaped=$(printf '%s\n' "$val" | sed -e 's/[&\\/]/\\&/g')
  if grep -qE "^${key}=" "$file" 2>/dev/null; then
    sed -i "s|^${key}=.*|${key}=${escaped}|" "$file"
  else
    echo "${key}=${val}" >> "$file"
  fi
}

is_port_owned_by_sogand() {
  local port="$1"
  if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx 'sogand_beauty_app'; then
    local mapped
    mapped=$(docker port sogand_beauty_app 4000/tcp 2>/dev/null | sed -n 's/.*:\([0-9]*\)$/\1/p' | head -n 1 || true)
    [[ "$mapped" == "$port" ]] && return 0
  fi
  return 1
}

is_port_free() {
  local port="$1"
  if is_port_owned_by_sogand "$port"; then
    return 0
  fi
  if command -v ss >/dev/null 2>&1; then
    ! ss -tlnH 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${port}$"
    return $?
  elif command -v netstat >/dev/null 2>&1; then
    ! netstat -tln 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${port}$"
    return $?
  elif command -v python3 >/dev/null 2>&1; then
    python3 -c "import socket,sys; s=socket.socket(); rc=s.connect_ex(('127.0.0.1',$port)); s.close(); sys.exit(0 if rc!=0 else 1)"
    return $?
  fi
  return 0
}

find_free_port() {
  local start="${1:-4000}"
  local p="$start"
  while [[ "$p" -le 4999 ]]; do
    if is_port_free "$p"; then
      echo "$p"
      return 0
    fi
    p=$((p + 1))
  done
  return 1
}

ensure_prerequisites() {
  local missing_pkgs=()
  command -v curl >/dev/null 2>&1 || missing_pkgs+=(curl)
  command -v git >/dev/null 2>&1 || missing_pkgs+=(git)
  command -v openssl >/dev/null 2>&1 || missing_pkgs+=(openssl)
  command -v rsync >/dev/null 2>&1 || missing_pkgs+=(rsync)

  if [[ ${#missing_pkgs[@]} -gt 0 ]]; then
    log_info "نصب پیش‌نیازهای پایه (${missing_pkgs[*]})..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq "${missing_pkgs[@]}"
  fi

  if ! command -v docker >/dev/null 2>&1; then
    log_info "نصب رسمی Docker Engine (بدون تغییر در سرویس‌های دیگر)..."
    curl -fsSL https://get.docker.com | sh
    systemctl enable --now docker
  fi

  if ! docker compose version >/dev/null 2>&1; then
    log_info "نصب پلاگین docker-compose-plugin..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq docker-compose-plugin
  fi
}

check_nginx_domain_collision() {
  local dom="$1"
  [[ -z "$dom" || ! -d /etc/nginx/sites-enabled ]] && return 0
  local f
  for f in /etc/nginx/sites-enabled/*; do
    [[ -e "$f" ]] || continue
    [[ "$(basename "$f")" == "sogand-beauty.conf" ]] && continue
    if grep -E "^\s*server_name\b" "$f" 2>/dev/null | grep -qE "(^|[[:space:]])${dom//./\\.}([[:space:]]|;|$)"; then
      die "تداخل دامنه در Nginx! دامنه «${dom}» هم‌اکنون در فایل ${f} فعال است. برای حفظ امنیت پروژه‌های دیگر نصب متوقف شد."
    fi
  done
}

configure_nginx_and_ssl() {
  local dom="$1"
  local port="$2"
  local conf_avail="/etc/nginx/sites-available/sogand-beauty.conf"
  local conf_enabled="/etc/nginx/sites-enabled/sogand-beauty.conf"
  local env_file="$INSTALL_DIR/config/.env.production"

  if ! command -v nginx >/dev/null 2>&1; then
    log_info "نصب Nginx..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq nginx
    systemctl enable --now nginx
  fi

  check_nginx_domain_collision "$dom"

  # Backup ONLY sogand-beauty.conf if updating
  local bak=""
  if [[ -f "$conf_avail" ]]; then
    bak="$(mktemp)"
    cp -a "$conf_avail" "$bak"
  fi

  # Preserve existing Certbot SSL vhost block on upgrades if domain matches and SSL is active
  if [[ -f "$conf_avail" ]] && grep -q "ssl_certificate" "$conf_avail" && grep -qE "\b${dom//./\\.}\b" "$conf_avail"; then
    log_info "حفظ گواهی SSL موجود در sogand-beauty.conf و همگام‌سازی پورت 127.0.0.1:${port}..."
    sed -i -E "s|proxy_pass http://127\.0\.0\.1:[0-9]+;|proxy_pass http://127.0.0.1:${port};|g" "$conf_avail"
  else
    cat > "$conf_avail" <<EOF
# Isolated Nginx Reverse Proxy for Sogand Beauty
server {
    listen 80;
    listen [::]:80;
    server_name ${dom};

    client_max_body_size 15M;

    gzip on;
    gzip_vary on;
    gzip_proxied any;
    gzip_comp_level 6;
    gzip_min_length 1024;
    gzip_types text/plain text/css text/javascript application/javascript application/json application/xml image/svg+xml;

    location /assets/ {
        proxy_pass http://127.0.0.1:${port};
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        add_header Cache-Control "public, max-age=31536000, immutable";
    }

    location /uploads/ {
        proxy_pass http://127.0.0.1:${port};
        proxy_http_version 1.1;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        add_header X-Content-Type-Options "nosniff" always;
        add_header Cache-Control "public, max-age=86400";
    }

    location / {
        proxy_pass http://127.0.0.1:${port};
        proxy_http_version 1.1;
        proxy_set_header Upgrade \$http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_set_header X-Forwarded-For \$proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto \$scheme;
        proxy_read_timeout 60s;
        proxy_send_timeout 60s;
    }
}
EOF
  fi

  ln -sfn "$conf_avail" "$conf_enabled"

  if ! nginx -t >/dev/null 2>&1; then
    log_err "تست پیکربندی Nginx ناموفق بود؛ بازگردانی خودکار فایل sogand-beauty.conf..."
    if [[ -n "$bak" && -f "$bak" ]]; then
      mv "$bak" "$conf_avail"
    else
      rm -f "$conf_enabled" "$conf_avail"
    fi
    die "خطا در nginx -t؛ هیچ تغییر مخربی روی سرور باقی نماند."
  fi
  [[ -n "$bak" ]] && rm -f "$bak"
  systemctl reload nginx
  log_ok "کانفیگ ایزوله Nginx برای ${dom} -> 127.0.0.1:${port} با reload ایمن اعمال شد."

  # Automated Certbot SSL
  if [[ "$SSL_MODE" == "yes" ]]; then
    if ! command -v certbot >/dev/null 2>&1 || ! dpkg -s python3-certbot-nginx >/dev/null 2>&1; then
      log_info "نصب Certbot و پلاگین Nginx..."
      export DEBIAN_FRONTEND=noninteractive
      apt-get update -qq
      apt-get install -y -qq certbot python3-certbot-nginx
    fi

    local server_ip=""
    local domain_ips=""
    server_ip=$(curl -4fsSL --max-time 5 https://api.ipify.org 2>/dev/null || curl -4fsSL --max-time 5 https://ifconfig.me 2>/dev/null || true)
    domain_ips=$(getent ahostsv4 "$dom" 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' ' || true)

    local run_certbot=true
    if [[ "$FORCE_SSL" == false && -n "$server_ip" ]] && ! echo "$domain_ips" | grep -qw "$server_ip"; then
      log_warn "هشدار پیش‌نیاز DNS: رکورد A دامنه «${dom}» (${domain_ips:-نامشخص}) به IP این سرور (${server_ip}) اشاره نمی‌کند."
      if [[ "$UNATTENDED" == true ]]; then
        log_warn "برای جلوگیری از محدودیت Let's Encrypt در حالت خودکار، صدور SSL فعلاً رد شد. پس از تنظیم DNS دستور زیر را بزنید:"
        log_warn "  sogand ssl"
        run_certbot=false
      else
        local ans=""
        read_input "آیا با وجود تفاوت DNS (مثلاً پشت CDN) صدور گواهی SSL تلاش شود؟ [y/N]: " ans "n"
        [[ "$ans" =~ ^[Yy]$ ]] || run_certbot=false
      fi
    fi

    if [[ "$run_certbot" == true ]]; then
      local email_args=(--register-unsafely-without-email)
      if [[ -n "$SSL_EMAIL" ]]; then
        email_args=(--email "$SSL_EMAIL")
      fi

      log_info "درخواست و نصب خودکار گواهی SSL از Let's Encrypt برای ${dom}..."
      if certbot --nginx -d "$dom" --redirect --non-interactive --agree-tos "${email_args[@]}"; then
        systemctl enable --now certbot.timer >/dev/null 2>&1 || true
        upsert_env "$env_file" "APP_BASE_URL" "https://${dom}"
        upsert_env "$env_file" "ALLOWED_ORIGINS" "https://${dom}"
        log_ok "گواهی SSL معتبر برای https://${dom} نصب و تمدید خودکار فعال شد."
        docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" up -d app
      else
        log_warn "صدور گواهی Certbot با خطا مواجه شد؛ سایت فعلاً روی HTTP در دسترس است. پس از رفع مشکل DNS اجرا کنید: sogand ssl"
      fi
    fi
  fi
}

sync_source_code() {
  local script_dir=""
  if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
    script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  fi

  local local_src=""
  if [[ -n "$script_dir" && -f "$script_dir/Dockerfile" && -d "$script_dir/backend" ]]; then
    local_src="$script_dir"
  elif [[ -f "$PWD/Dockerfile" && -d "$PWD/backend" ]]; then
    local_src="$PWD"
  fi

  mkdir -p "$INSTALL_DIR/app"

  if [[ -n "$local_src" ]]; then
    if [[ "$(readlink -f "$local_src")" != "$(readlink -f "$INSTALL_DIR/app")" ]]; then
      log_info "همگام‌سازی کد منبع از مسیر محلی به ${INSTALL_DIR}/app ..."
      rsync -a --delete \
        --exclude 'node_modules' \
        --exclude 'dist' \
        --exclude '.env' \
        --exclude '.env.production' \
        --exclude 'data' \
        --exclude 'backups' \
        --exclude 'logs' \
        --exclude 'backend/uploads/*' \
        "$local_src/" "$INSTALL_DIR/app/"
    fi
  else
    if [[ -d "$INSTALL_DIR/app/.git" ]]; then
      log_info "به‌روزرسانی سورس از مخزن گیت (${BRANCH})..."
      git -C "$INSTALL_DIR/app" fetch origin "$BRANCH"
      git -C "$INSTALL_DIR/app" checkout "$BRANCH"
      git -C "$INSTALL_DIR/app" pull --ff-only origin "$BRANCH"
    else
      log_info "دریافت سورس پروژه از ${REPO_URL} (شاخه ${BRANCH})..."
      rm -rf "$INSTALL_DIR/app"
      git clone --branch "$BRANCH" --depth 1 "$REPO_URL" "$INSTALL_DIR/app"
    fi
  fi
}

main() {
  parse_args "$@"

  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    die "این نصب‌کننده باید با دسترسی root یا sudo اجرا شود."
  fi

  DOMAIN="$(sanitize_domain "$DOMAIN")"
  if [[ -n "$DOMAIN" && "$SSL_MODE" == "auto" ]]; then
    SSL_MODE="yes"
  elif [[ -z "$DOMAIN" ]]; then
    SSL_MODE="no"
  fi

  clear 2>/dev/null || true
  echo -e "${PINK}╔════════════════════════════════════════════════════════════════════╗${NC}"
  echo -e "${PINK}║${NC}  ${BOLD}Sogand Beauty (Gloss Dream) — Isolated Production Installer${NC}       ${PINK}║${NC}"
  echo -e "${PINK}╚════════════════════════════════════════════════════════════════════╝${NC}"

  ensure_prerequisites

  mkdir -p "$INSTALL_DIR"/{app,config,data/uploads,backups,logs,bin}
  chmod 755 "$INSTALL_DIR"

  local env_file="$INSTALL_DIR/config/.env.production"
  local is_upgrade=false
  [[ -f "$env_file" ]] && is_upgrade=true

  # Pre-upgrade safety backup
  if [[ "$is_upgrade" == true ]]; then
    log_warn "نصب قبلی در ${INSTALL_DIR} شناسایی شد؛ حالت ارتقا ایمن (In-Place Upgrade) فعال گردید."
    set -a; source "$env_file"; set +a
    if docker ps --format '{{.Names}}' | grep -qx 'sogand_beauty_postgres' && [[ -x "$INSTALL_DIR/app/deploy/backup-db.sh" ]]; then
      log_info "گرفتن بکاپ خودکار پیش از ارتقا..."
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$INSTALL_DIR/app/deploy/backup-db.sh" >>"$INSTALL_DIR/logs/install.log" 2>&1 || true
    fi
  fi

  # Interactive prompts (only if fresh install OR non--yes without overrides)
  if [[ "$UNATTENDED" == false && "$is_upgrade" == false ]]; then
    if [[ -z "$DOMAIN" ]]; then
      read_input "دامنه سایت (اختیاری - مثال: sogand-beauty.ir | Enter برای فقط لوکال): " DOMAIN ""
      DOMAIN="$(sanitize_domain "$DOMAIN")"
    fi
    if [[ -n "$DOMAIN" && "$NO_NGINX" == false ]]; then
      local ssl_ans=""
      read_input "نصب خودکار گواهی SSL رایگان (Let's Encrypt) برای ${DOMAIN}؟ [Y/n]: " ssl_ans "y"
      if [[ "$ssl_ans" =~ ^[Nn]$ ]]; then
        SSL_MODE="no"
      else
        SSL_MODE="yes"
        if [[ -z "$SSL_EMAIL" ]]; then
          read_input "ایمیل جهت اعلان تمدید SSL (اختیاری - Enter برای رد کردن): " SSL_EMAIL ""
        fi
      fi
    fi

    if [[ -z "$SMS_PROVIDER_ARG" ]]; then
      echo -e "${CYAN}انتخاب پنل پیامک:${NC} 1) console (آزمایشی/توسعه)  2) kavenegar  3) smsir"
      local sms_choice=""
      read_input "گزینه [1-3، پیش‌فرض 1]: " sms_choice "1"
      case "$sms_choice" in
        2) SMS_PROVIDER_ARG="kavenegar" ;;
        3) SMS_PROVIDER_ARG="smsir" ;;
        *) SMS_PROVIDER_ARG="console" ;;
      esac
    fi

    if [[ -z "$PAYMENT_PROVIDER_ARG" ]]; then
      echo -e "${CYAN}انتخاب درگاه پرداخت:${NC} 1) mock (شبیه‌ساز شاپرک)  2) zarinpal  3) zibal"
      local pay_choice=""
      read_input "گزینه [1-3، پیش‌فرض 1]: " pay_choice "1"
      case "$pay_choice" in
        2) PAYMENT_PROVIDER_ARG="zarinpal" ;;
        3) PAYMENT_PROVIDER_ARG="zibal" ;;
        *) PAYMENT_PROVIDER_ARG="mock" ;;
      esac
    fi

    if [[ -z "$ADMIN_PASS" ]]; then
      read_input "رمز عبور مدیر ارشد (director.sogand) [Enter برای تولید رمز تصادفی امن ۱۶ کاراکتری]: " ADMIN_PASS ""
    fi
  fi

  # Determine Port cleanly without collisions
  local preferred_port="${REQ_PORT:-${APP_HOST_PORT:-$DEFAULT_PORT}}"
  local resolved_port
  if is_port_free "$preferred_port"; then
    resolved_port="$preferred_port"
  else
    resolved_port="$(find_free_port $((preferred_port + 1)))" || die "هیچ پورت آزادی در بازه 4000-4999 یافت نشد."
    log_warn "پورت ${preferred_port} توسط پروژه دیگری اشغال است؛ پورت آزاد ${resolved_port} برای sogand-beauty انتخاب شد."
  fi

  sync_source_code

  # Build / Update isolated .env.production
  if [[ "$is_upgrade" == false ]]; then
    local pg_user="sogand_beauty_admin"
    local pg_db="sogand_beauty_prod"
    local pg_pass jwt_secret paya_pin sms_prov pay_prov base_url origins
    pg_pass="$(openssl rand -hex 16)"
    jwt_secret="$(openssl rand -hex 32)"
    paya_pin="$(awk 'BEGIN{srand(); printf "%06d", int(rand()*900000)+100000}')"
    [[ -z "$ADMIN_PASS" ]] && ADMIN_PASS="Sg$(openssl rand -hex 7)"
    if [[ ${#ADMIN_PASS} -lt 8 ]]; then
      die "رمز مدیر باید حداقل ۸ کاراکتر باشد."
    fi

    sms_prov="${SMS_PROVIDER_ARG:-console}"
    pay_prov="${PAYMENT_PROVIDER_ARG:-mock}"
    if [[ -n "$DOMAIN" ]]; then
      base_url="http://${DOMAIN}"
      origins="https://${DOMAIN},http://${DOMAIN}"
    else
      base_url="http://127.0.0.1:${resolved_port}"
      origins="http://127.0.0.1:${resolved_port}"
    fi

    cat > "$env_file" <<EOF
NODE_ENV=production
PORT=4000
HOST=0.0.0.0
APP_HOST_PORT=${resolved_port}
LOG_LEVEL=info
SOGAND_UPLOADS_DIR=${INSTALL_DIR}/data/uploads

POSTGRES_USER=${pg_user}
POSTGRES_PASSWORD=${pg_pass}
POSTGRES_DB=${pg_db}
DATABASE_URL=postgresql://${pg_user}:${pg_pass}@postgres:5432/${pg_db}?schema=public

JWT_SECRET=${jwt_secret}
ALLOWED_ORIGINS=${origins}
APP_BASE_URL=${base_url}
PAYA_SETTLE_PIN=${paya_pin}

SMS_PROVIDER=${sms_prov}
KAVENEGAR_API_KEY=
SMS_TEMPLATE_OTP=sogand-otp
SMS_TEMPLATE_BOOKING=sogand-booking
SMS_TEMPLATE_ORDER=sogand-order
SMS_TEMPLATE_WORKSHOP=sogand-workshop
SMSIR_API_KEY=
SMSIR_TEMPLATE_OTP=
SMSIR_TEMPLATE_BOOKING=
SMSIR_TEMPLATE_ORDER=
SMSIR_TEMPLATE_WORKSHOP=

PAYMENT_PROVIDER=${pay_prov}
ZARINPAL_MERCHANT_ID=
ZARINPAL_SANDBOX=true
ZIBAL_MERCHANT=
EOF
    chmod 600 "$env_file"
  else
    upsert_env "$env_file" "APP_HOST_PORT" "$resolved_port"
    upsert_env "$env_file" "SOGAND_UPLOADS_DIR" "${INSTALL_DIR}/data/uploads"
    [[ -n "$SMS_PROVIDER_ARG" ]] && upsert_env "$env_file" "SMS_PROVIDER" "$SMS_PROVIDER_ARG"
    [[ -n "$PAYMENT_PROVIDER_ARG" ]] && upsert_env "$env_file" "PAYMENT_PROVIDER" "$PAYMENT_PROVIDER_ARG"
    [[ -n "$DOMAIN" ]] && upsert_env "$env_file" "APP_BASE_URL" "http://${DOMAIN}"
  fi

  # Permissions for container non-root `node` UID 1000
  chown -R 1000:1000 "$INSTALL_DIR/data/uploads"
  chmod 775 "$INSTALL_DIR/data/uploads"

  log_info "ساخت ایمیج و راه‌اندازی استک ایزوله Docker (پروژه: ${PROJECT_NAME})..."
  docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" up -d --build

  log_info "انتظار برای سلامت سرویس و اجرای مایگریشن‌ها (http://127.0.0.1:${resolved_port}/api/v1/health)..."
  local attempt=0
  until curl -fsS "http://127.0.0.1:${resolved_port}/api/v1/health" >/dev/null 2>&1; do
    attempt=$((attempt + 1))
    if [[ "$attempt" -ge 45 ]]; then
      docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" logs --tail=60 app
      die "سرویس در زمان مقرر آماده نشد."
    fi
    sleep 2
  done
  log_ok "بک‌اند و دیتابیس با موفقیت راه‌اندازی شدند."

  if [[ "$is_upgrade" == false ]]; then
    log_info "بارگذاری داده‌های اولیه (Idempotent Seed) و چرخش فوری رمز مدیر ارشد..."
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T app npx tsx prisma/seed.ts
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T app npx tsx scripts/reset-admin-password.ts director.sogand "$ADMIN_PASS"
    log_ok "رمز عبور پیش‌فرض حذف و رمز اختصاصی مدیر روی director.sogand تنظیم شد."
  elif [[ -n "$ADMIN_PASS" ]]; then
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T app npx tsx scripts/reset-admin-password.ts director.sogand "$ADMIN_PASS"
    log_ok "رمز مدیر ارشد به‌روزرسانی شد."
  fi

  # Isolated Nginx & SSL setup
  if [[ "$NO_NGINX" == false && -n "$DOMAIN" ]]; then
    configure_nginx_and_ssl "$DOMAIN" "$resolved_port"
  fi

  # Install CLI menu & symlink (short command: sogand; remove stale sogand-beauty link on upgrade)
  cp "$INSTALL_DIR/app/deploy/sogand-beauty.sh" "$INSTALL_DIR/bin/sogand-beauty.sh"
  chmod 750 "$INSTALL_DIR/bin/sogand-beauty.sh"
  chmod +x "$INSTALL_DIR/app/deploy/backup-db.sh" "$INSTALL_DIR/app/deploy/deploy-ubuntu.sh"
  rm -f /usr/local/bin/sogand-beauty
  ln -sfn "$INSTALL_DIR/bin/sogand-beauty.sh" /usr/local/bin/sogand

  # Isolated Cron Job
  if [[ "$NO_BACKUP_CRON" == false ]]; then
    cat > /etc/cron.d/sogand-beauty <<EOF
# Nightly automated backup for Sogand Beauty (PostgreSQL + Uploads)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
0 3 * * * root SOGAND_INSTALL_DIR=${INSTALL_DIR} ${INSTALL_DIR}/app/deploy/backup-db.sh >> ${INSTALL_DIR}/logs/backup.log 2>&1
EOF
    chmod 644 /etc/cron.d/sogand-beauty
    log_ok "بکاپ خودکار شبانه در /etc/cron.d/sogand-beauty فعال شد (ساعت ۰۳:۰۰ بامداد)."
  fi

  # Save root-only install-result.env summary
  set -a; source "$env_file"; set +a
  local final_url="$APP_BASE_URL"
  local ssl_state="Not Configured"
  if [[ -n "$DOMAIN" && -f "/etc/letsencrypt/live/${DOMAIN}/fullchain.pem" ]]; then
    ssl_state="Let's Encrypt Active"
  fi

  cat > "$INSTALL_DIR/config/install-result.env" <<EOF
INSTALL_DIR=${INSTALL_DIR}
INSTALL_DATE=$(date -Iseconds)
DOMAIN=${DOMAIN:-none}
ACCESS_URL=${final_url}
LOOPBACK_PORT=${resolved_port}
SSL_STATUS=${ssl_state}
ADMIN_USERNAME=director.sogand
ADMIN_PASSWORD=${ADMIN_PASS:-[UNCHANGED_UPGRADE]}
PAYA_SETTLE_PIN=${PAYA_SETTLE_PIN}
SMS_PROVIDER=${SMS_PROVIDER}
PAYMENT_PROVIDER=${PAYMENT_PROVIDER}
EOF
  chmod 600 "$INSTALL_DIR/config/install-result.env"

  echo ""
  echo -e "${PINK}╔════════════════════════════════════════════════════════════════════╗${NC}"
  echo -e "${PINK}║${NC}  ${GREEN}${BOLD}✔ نصب و راه‌اندازی ایزوله Sogand Beauty با موفقیت انجام شد!${NC}       ${PINK}║${NC}"
  echo -e "${PINK}╠════════════════════════════════════════════════════════════════════╣${NC}"
  printf "${PINK}║${NC}  %-22s ${BOLD}%s${NC}\n" "آدرس وب‌سایت:" "${final_url}"
  printf "${PINK}║${NC}  %-22s ${BOLD}%s${NC}\n" "ورود پنل مدیریت:" "${final_url}/admin-login.html"
  printf "${PINK}║${NC}  %-22s %s\n" "پورت لوپ‌بک:" "127.0.0.1:${resolved_port}"
  printf "${PINK}║${NC}  %-22s %s\n" "وضعیت گواهی SSL:" "${ssl_state}"
  printf "${PINK}║${NC}  %-22s %s\n" "نام کاربری مدیر کل:" "director.sogand"
  if [[ -n "$ADMIN_PASS" ]]; then
    printf "${PINK}║${NC}  %-22s ${YELLOW}${BOLD}%s${NC}\n" "رمز مدیر کل:" "${ADMIN_PASS}"
  fi
  printf "${PINK}║${NC}  %-22s ${YELLOW}%s${NC}\n" "پین تسویه پایا:" "${PAYA_SETTLE_PIN}"
  printf "${PINK}║${NC}  %-22s %s\n" "سرویس پیامک / درگاه:" "${SMS_PROVIDER} / ${PAYMENT_PROVIDER}"
  printf "${PINK}║${NC}  %-22s ${CYAN}${BOLD}%s${NC}\n" "دستور منوی مدیریت:" "sudo sogand"
  printf "${PINK}║${NC}  %-22s %s\n" "مسیر ایزوله پروژه:" "${INSTALL_DIR}"
  echo -e "${PINK}╚════════════════════════════════════════════════════════════════════╝${NC}"
  echo -e "${DIM}خلاصه اطلاعات با دسترسی فقط-root ذخیره شد: ${INSTALL_DIR}/config/install-result.env${NC}"
}

main "$@"
