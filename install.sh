#!/usr/bin/env bash
export LC_ALL="${LC_ALL:-C.UTF-8}"
set -euo pipefail

# ==============================================================================
# Sogand Beauty (Gloss Dream) - Isolated Production Ubuntu Installer & Upgrader
# Install Dir : /opt/sogand-beauty
# CLI Command : sogand (/usr/local/bin/sogand -> bin/sogand-beauty.sh)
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

# ANSI Colors
CYAN='\033[0;36m'
MAGENTA='\033[38;5;205m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

log_step() { echo -e "\n${CYAN}${BOLD}$1${NC} $2"; }
log_info() { echo -e "  ${CYAN}[INFO]${NC} $*"; }
log_ok()   { echo -e "  ${GREEN}[OK]${NC}   $*"; }
log_warn() { echo -e "  ${YELLOW}[WARN]${NC} $*"; }
log_err()  { echo -e "  ${RED}[ERR]${NC}  $*" >&2; }
die()      { log_err "$*"; exit 1; }

BOX_W=64
box_line() {
  local char="$1" left="$2" right="$3"
  local fill
  printf -v fill '%*s' $((BOX_W - 2)) ''
  fill="${fill// /$char}"
  echo -e "${CYAN}${left}${fill}${right}${NC}"
}
box_top() { box_line "─" "┌" "┐"; }
box_mid() { box_line "─" "├" "┤"; }
box_bot() { box_line "─" "└" "┘"; }

box_center() {
  local text="$1" color="${2:-$BOLD}"
  local inner=$((BOX_W - 2))
  local clean="${text//●/x}"; clean="${clean//✓/x}"; clean="${clean//✗/x}"
  local len=${#clean}
  if [[ "$len" -ge "$inner" ]]; then
    printf "${CYAN}│${NC}${color}%-${inner}s${NC}${CYAN}│${NC}\n" "${text:0:$inner}"
    return
  fi
  local pad_l=$(( (inner - len) / 2 ))
  local pad_r=$(( inner - len - pad_l ))
  printf "${CYAN}│${NC}%*s${color}%s${NC}%*s${CYAN}│${NC}\n" "$pad_l" "" "$text" "$pad_r" ""
}

box_kv() {
  local key="$1" val="$2" val_color="${3:-$NC}"
  local inner=$((BOX_W - 2))
  local prefix
  prefix="$(printf "  %-13s : " "$key")"
  local avail=$((inner - ${#prefix}))
  local clean="${val//●/x}"; clean="${clean//✓/x}"; clean="${clean//✗/x}"
  if [[ ${#clean} -gt "$avail" ]]; then
    val="${val:0:$((avail - 3))}..."
    clean="${val//●/x}"; clean="${clean//✓/x}"; clean="${clean//✗/x}"
  fi
  local pad=$((avail - ${#clean}))
  printf "${CYAN}│${NC}%s${val_color}%s${NC}%*s${CYAN}│${NC}\n" "$prefix" "$val" "$pad" ""
}

show_help() {
  cat <<'EOF'
Sogand Beauty (Gloss Dream) - Isolated Ubuntu Production Installer

Usage:
  sudo bash install.sh [OPTIONS]
  bash <(curl -fsSL https://raw.githubusercontent.com/AbolfazlTafakori/sogand-beauty/main/install.sh) [OPTIONS]

Options:
  --dir <path>             Isolated install directory (default: /opt/sogand-beauty)
  --repo <url>             Git repository URL (default: https://github.com/AbolfazlTafakori/sogand-beauty.git)
  --branch <branch>        Git branch to deploy (default: main)
  --port <port>            Loopback host port for app (default: auto free port from 4000)
  --domain <domain>        Domain name for isolated Nginx vhost & SSL (e.g. beauty.example.com)
  --ssl                    Enable Let's Encrypt Certbot SSL when domain is set (default with --domain)
  --no-ssl                 Configure HTTP-only Nginx without Certbot SSL
  --ssl-email <email>      Email for Let's Encrypt renewal notices
  --force-ssl              Run Certbot even if DNS IPv4 differs from server IPv4 (e.g. Cloudflare)
  --no-nginx               Skip Nginx/Certbot configuration (use your own reverse proxy)
  --admin-pass <password>  Initial password for Owner (director.sogand); 16-char random if omitted
  --sms <provider>         SMS provider: console | kavenegar | smsir (default: console)
  --payment <provider>     Payment provider: mock | zarinpal | zibal (default: mock)
  --no-backup-cron         Skip nightly /etc/cron.d/sogand-beauty backup schedule
  -y, --yes                Non-interactive unattended mode with secure defaults
  -h, --help               Show this help message and exit

Examples:
  sudo bash install.sh --domain beauty.example.com --ssl-email admin@example.com -y
  sudo bash install.sh --port 4010 --no-nginx --sms kavenegar --payment zarinpal -y
EOF
}

parse_args() {
  while [[ $# -gt 0 ]]; do
    case "$1" in
      --dir)            INSTALL_DIR="${2:?Missing value for --dir}"; shift 2 ;;
      --repo)           REPO_URL="${2:?Missing value for --repo}"; shift 2 ;;
      --branch)         BRANCH="${2:?Missing value for --branch}"; shift 2 ;;
      --port)           REQ_PORT="${2:?Missing value for --port}"; shift 2 ;;
      --domain)         DOMAIN="${2:?Missing value for --domain}"; shift 2 ;;
      --ssl)            SSL_MODE="yes"; shift ;;
      --no-ssl)         SSL_MODE="no"; shift ;;
      --ssl-email)      SSL_EMAIL="${2:?Missing value for --ssl-email}"; shift 2 ;;
      --force-ssl)      FORCE_SSL=true; shift ;;
      --no-nginx)       NO_NGINX=true; shift ;;
      --admin-pass)     ADMIN_PASS="${2:?Missing value for --admin-pass}"; shift 2 ;;
      --sms)            SMS_PROVIDER_ARG="${2:?Missing value for --sms}"; shift 2 ;;
      --payment)        PAYMENT_PROVIDER_ARG="${2:?Missing value for --payment}"; shift 2 ;;
      --no-backup-cron) NO_BACKUP_CRON=true; shift ;;
      -y|--yes)         UNATTENDED=true; shift ;;
      -h|--help)        show_help; exit 0 ;;
      *)                die "Unknown argument: $1 (run with --help for usage)" ;;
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

load_env_safe() {
  local file="$1"
  [[ -f "$file" ]] || return 0
  local line k v
  while IFS= read -r line || [[ -n "$line" ]]; do
    [[ -z "$line" || "$line" =~ ^[[:space:]]*# ]] && continue
    if [[ "$line" =~ ^([A-Za-z_][A-Za-z0-9_]*)=(.*)$ ]]; then
      k="${BASH_REMATCH[1]}"
      v="${BASH_REMATCH[2]}"
      printf -v "$k" '%s' "$v"
      export "$k"
    fi
  done < "$file"
}

quote_sh() {
  local val="${1:-}"
  printf "'%s'" "${val//\'/\'\\\'\'}"
}

upsert_env() {
  local file="$1"
  local key="$2"
  local val="$3"
  local tmp
  tmp="$(mktemp)"
  if [[ -f "$file" ]]; then
    SOGAND_ENV_K="$key" SOGAND_ENV_V="$val" awk '
      BEGIN { k = ENVIRON["SOGAND_ENV_K"]; v = ENVIRON["SOGAND_ENV_V"]; found = 0 }
      index($0, k "=") == 1 { print k "=" v; found = 1; next }
      { print }
      END { if (!found) print k "=" v }
    ' "$file" > "$tmp"
  else
    printf '%s=%s\n' "$key" "$val" > "$tmp"
  fi
  mv "$tmp" "$file"
  chmod 600 "$file"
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
  elif command -v node >/dev/null 2>&1; then
    node -e "const n=require('net').connect($port,'127.0.0.1',()=>{n.end();process.exit(1)}).on('error',()=>process.exit(0));"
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
    log_info "Installing base packages (${missing_pkgs[*]})..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq "${missing_pkgs[@]}"
  fi

  if ! command -v docker >/dev/null 2>&1; then
    log_info "Installing Docker Engine (isolated multi-arch setup)..."
    curl -fsSL https://get.docker.com | sh
    systemctl enable --now docker
  fi

  if ! docker compose version >/dev/null 2>&1; then
    log_info "Installing docker-compose-plugin..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq docker-compose-plugin
  fi
  log_ok "Environment prerequisites ready (Docker + Compose + Git + OpenSSL)."
}

open_firewall_http() {
  # Open HTTP/HTTPS so Let's Encrypt ACME http-01 challenges and the public
  # site are reachable. Without this, an active ufw silently blocks 80/443 and
  # Certbot issuance fails ("Timeout during connect" / challenge 404).
  if command -v ufw >/dev/null 2>&1 && ufw status 2>/dev/null | grep -qi '^Status: active'; then
    log_info "Active ufw firewall detected; allowing inbound 80/tcp and 443/tcp..."
    ufw allow 80/tcp  >/dev/null 2>&1 || true
    ufw allow 443/tcp >/dev/null 2>&1 || true
    ufw reload        >/dev/null 2>&1 || true
    log_ok "Firewall ports 80 and 443 are open for Nginx + Certbot."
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
      die "Nginx domain collision: '${dom}' is already configured in ${f}. Aborting to protect sibling project."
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
    log_info "Installing Nginx..."
    export DEBIAN_FRONTEND=noninteractive
    apt-get update -qq
    apt-get install -y -qq nginx
    systemctl enable --now nginx
  fi

  check_nginx_domain_collision "$dom"
  open_firewall_http

  local bak=""
  if [[ -f "$conf_avail" ]]; then
    bak="$(mktemp)"
    cp -a "$conf_avail" "$bak"
  fi

  if [[ -f "$conf_avail" ]] && grep -q "ssl_certificate" "$conf_avail" && grep -qE "\b${dom//./\\.}\b" "$conf_avail"; then
    log_info "Preserving active SSL block in sogand-beauty.conf; updating upstream 127.0.0.1:${port}..."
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
    log_err "nginx -t failed; rolling back only sogand-beauty.conf..."
    if [[ -n "$bak" && -f "$bak" ]]; then
      mv "$bak" "$conf_avail"
    else
      rm -f "$conf_enabled" "$conf_avail"
    fi
    die "Nginx configuration test failed. Sibling sites were untouched."
  fi
  [[ -n "$bak" ]] && rm -f "$bak"
  systemctl reload nginx
  log_ok "Isolated Nginx vhost active: ${dom} -> 127.0.0.1:${port}"

  if [[ "$SSL_MODE" == "yes" ]]; then
    if ! command -v certbot >/dev/null 2>&1 || ! dpkg -s python3-certbot-nginx >/dev/null 2>&1; then
      log_info "Installing Certbot + Nginx plugin..."
      export DEBIAN_FRONTEND=noninteractive
      apt-get update -qq
      apt-get install -y -qq certbot python3-certbot-nginx
    fi

    local server_ip=""
    local domain_ips=""
    server_ip=$(curl -4fsSL --max-time 5 https://api.ipify.org 2>/dev/null || curl -4fsSL --max-time 5 https://ifconfig.me 2>/dev/null || true)
    domain_ips=$(getent ahostsv4 "$dom" 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' ' || true)

    local run_certbot=true
    if [[ "$FORCE_SSL" == false && -n "$server_ip" ]] && ! echo "$domain_ips" | grep -qFw "$server_ip"; then
      log_warn "DNS pre-flight: A record for '${dom}' (${domain_ips:-none}) does not match server IP (${server_ip})."
      if [[ "$UNATTENDED" == true ]]; then
        log_warn "Skipping SSL in unattended mode to avoid Let's Encrypt rate limits."
        log_warn "Once DNS propagates, issue SSL anytime with: sudo sogand ssl"
        run_certbot=false
      else
        local ans=""
        read_input "  Continue Certbot SSL anyway (e.g. proxied DNS)? [y/N]: " ans "n"
        [[ "$ans" =~ ^[Yy]$ ]] || run_certbot=false
      fi
    fi

    if [[ "$run_certbot" == true ]]; then
      local email_args=(--register-unsafely-without-email)
      if [[ -n "$SSL_EMAIL" ]]; then
        email_args=(--email "$SSL_EMAIL")
      fi

      log_info "Requesting Let's Encrypt SSL certificate for ${dom}..."
      if certbot --nginx -d "$dom" --redirect --non-interactive --agree-tos "${email_args[@]}"; then
        systemctl enable --now certbot.timer >/dev/null 2>&1 || true
        upsert_env "$env_file" "APP_BASE_URL" "https://${dom}"
        upsert_env "$env_file" "ALLOWED_ORIGINS" "https://${dom}"
        log_ok "SSL enabled (https://${dom}) and APP_BASE_URL updated."
        docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" up -d --force-recreate app
      else
        log_warn "Certbot SSL failed; site remains available on HTTP. Run 'sudo sogand ssl' after DNS fixes."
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
      log_info "Syncing local checkout into ${INSTALL_DIR}/app..."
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
      log_info "Pulling latest source (${BRANCH}) in ${INSTALL_DIR}/app..."
      git -C "$INSTALL_DIR/app" fetch origin "$BRANCH"
      git -C "$INSTALL_DIR/app" checkout "$BRANCH"
      git -C "$INSTALL_DIR/app" pull --ff-only origin "$BRANCH"
    else
      log_info "Cloning ${REPO_URL} (${BRANCH})..."
      rm -rf "$INSTALL_DIR/app"
      git clone --branch "$BRANCH" --depth 1 "$REPO_URL" "$INSTALL_DIR/app"
    fi
  fi
  log_ok "Repository synced."
}

main() {
  parse_args "$@"

  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    die "This installer must run as root (try: sudo bash install.sh)"
  fi

  DOMAIN="$(sanitize_domain "$DOMAIN")"

  [[ -t 1 ]] && clear 2>/dev/null || true
  box_top
  box_center "Sogand Beauty - Ubuntu Installer" "$MAGENTA$BOLD"
  box_center "Isolated Stack: /opt/sogand-beauty | CLI: sogand" "$DIM"
  box_bot

  log_step "[1/7]" "Checking environment..."
  ensure_prerequisites

  mkdir -p "$INSTALL_DIR"/{app,config,data/uploads,backups,logs,bin}
  chmod 755 "$INSTALL_DIR"

  local env_file="$INSTALL_DIR/config/.env.production"
  local result_file="$INSTALL_DIR/config/install-result.env"
  local is_upgrade=false
  local is_partial=false
  if [[ -f "$env_file" && -f "$result_file" ]]; then
    is_upgrade=true
  elif [[ -f "$env_file" ]]; then
    is_partial=true
  fi

  local prev_saved_pass=""
  if [[ "$is_upgrade" == true ]]; then
    log_warn "Existing installation detected in ${INSTALL_DIR}. Running safe in-place upgrade."
    load_env_safe "$env_file"
    prev_saved_pass="$(set +u; (source "$result_file" 2>/dev/null && printf '%s' "${ADMIN_PASSWORD:-}") || true)"
    if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx 'sogand_beauty_postgres' && [[ -x "$INSTALL_DIR/app/deploy/backup-db.sh" ]]; then
      log_info "Creating pre-upgrade database backup..."
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$INSTALL_DIR/app/deploy/backup-db.sh" >>"$INSTALL_DIR/logs/install.log" 2>&1 || true
    fi
  elif [[ "$is_partial" == true ]]; then
    log_warn "Incomplete previous installation detected (missing install-result.env). Running safe recovery..."
    load_env_safe "$env_file"
    if [[ -z "$DOMAIN" && -n "${APP_BASE_URL:-}" ]]; then
      local prev_host
      prev_host="$(sanitize_domain "$APP_BASE_URL")"
      prev_host="${prev_host%%:*}"
      if [[ -n "$prev_host" && "$prev_host" != "127.0.0.1" && "$prev_host" != "localhost" ]]; then
        DOMAIN="$prev_host"
      fi
    fi
  fi

  local preferred_port="${REQ_PORT:-${APP_HOST_PORT:-$DEFAULT_PORT}}"
  local auto_port
  if is_port_free "$preferred_port"; then
    auto_port="$preferred_port"
  else
    auto_port="$(find_free_port $((preferred_port + 1)))" || die "No free loopback port available in 4000..4999."
    log_warn "Port ${preferred_port} is busy; detected free port: ${auto_port}"
  fi

  if [[ "$UNATTENDED" == false && "$is_upgrade" == false ]]; then
    echo ""
    if [[ -z "$DOMAIN" ]]; then
      read_input "  Domain name (optional, e.g. beauty.example.com | Enter for local only): " DOMAIN ""
    else
      local dom_ans=""
      read_input "  Domain name [${DOMAIN}]: " dom_ans "$DOMAIN"
      DOMAIN="$dom_ans"
    fi
    DOMAIN="$(sanitize_domain "$DOMAIN")"

    if [[ -n "$DOMAIN" && "$NO_NGINX" == false ]]; then
      if [[ "$SSL_MODE" == "auto" ]]; then
        local ssl_ans=""
        read_input "  Enable free Let's Encrypt SSL for ${DOMAIN}? [Y/n]: " ssl_ans "y"
        [[ "$ssl_ans" =~ ^[Nn]$ ]] && SSL_MODE="no" || SSL_MODE="yes"
      fi
      if [[ "$SSL_MODE" == "yes" && -z "$SSL_EMAIL" ]]; then
        read_input "  SSL renewal email (optional | Enter to skip): " SSL_EMAIL ""
      fi
    else
      SSL_MODE="no"
    fi

    if [[ -z "$REQ_PORT" ]]; then
      local port_ans=""
      read_input "  Internal loopback port [${auto_port}]: " port_ans "$auto_port"
      if [[ "$port_ans" =~ ^[0-9]+$ ]] && [[ "$port_ans" -ge 1024 && "$port_ans" -le 65535 ]]; then
        if is_port_free "$port_ans"; then
          auto_port="$port_ans"
        else
          log_warn "Port ${port_ans} is busy; keeping free port ${auto_port}."
        fi
      fi
    fi

    if [[ -z "$ADMIN_PASS" ]]; then
      read_input "  Owner password for director.sogand (Enter to auto-generate strong 16-char password): " ADMIN_PASS ""
    fi

    if [[ "$NO_BACKUP_CRON" == false ]]; then
      local cron_ans=""
      read_input "  Enable automatic nightly backups (03:30 AM)? [Y/n]: " cron_ans "y"
      [[ "$cron_ans" =~ ^[Nn]$ ]] && NO_BACKUP_CRON=true
    fi
  fi

  DOMAIN="$(sanitize_domain "$DOMAIN")"
  if [[ -n "$DOMAIN" && "$NO_NGINX" == false ]]; then
    [[ "$SSL_MODE" == "auto" ]] && SSL_MODE="yes"
  else
    SSL_MODE="no"
  fi

  if [[ -n "$ADMIN_PASS" && ${#ADMIN_PASS} -lt 8 ]]; then
    die "Owner password must be at least 8 characters."
  fi

  local resolved_port="$auto_port"
  if ! is_port_free "$resolved_port"; then
    resolved_port="$(find_free_port $((resolved_port + 1)))" || die "No free loopback port available in 4000..4999."
  fi

  log_step "[2/7]" "Syncing repository..."
  sync_source_code

  log_step "[3/7]" "Generating secrets..."
  if [[ "$is_upgrade" == false && "$is_partial" == false ]]; then
    local pg_user="sogand_beauty_admin"
    local pg_db="sogand_beauty_prod"
    local pg_pass jwt_secret paya_pin sms_prov pay_prov base_url origins
    pg_pass="$(openssl rand -hex 16)"
    jwt_secret="$(openssl rand -hex 32)"
    paya_pin="$(awk 'BEGIN{srand(); printf "%06d", int(rand()*900000)+100000}')"
    [[ -z "$ADMIN_PASS" ]] && ADMIN_PASS="Sg$(openssl rand -hex 7)"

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
    log_ok "Generated isolated secrets in ${env_file} (mode 0600)."
  else
    [[ "$is_partial" == true && -z "$ADMIN_PASS" ]] && ADMIN_PASS="Sg$(openssl rand -hex 7)"
    upsert_env "$env_file" "APP_HOST_PORT" "$resolved_port"
    upsert_env "$env_file" "SOGAND_UPLOADS_DIR" "${INSTALL_DIR}/data/uploads"
    [[ -n "$SMS_PROVIDER_ARG" ]] && upsert_env "$env_file" "SMS_PROVIDER" "$SMS_PROVIDER_ARG"
    [[ -n "$PAYMENT_PROVIDER_ARG" ]] && upsert_env "$env_file" "PAYMENT_PROVIDER" "$PAYMENT_PROVIDER_ARG"
    if [[ -n "$DOMAIN" ]]; then
      if [[ -f "/etc/letsencrypt/live/${DOMAIN}/fullchain.pem" ]]; then
        upsert_env "$env_file" "APP_BASE_URL" "https://${DOMAIN}"
      else
        upsert_env "$env_file" "APP_BASE_URL" "http://${DOMAIN}"
      fi
      upsert_env "$env_file" "ALLOWED_ORIGINS" "https://${DOMAIN},http://${DOMAIN}"
    elif [[ "$is_partial" == true ]]; then
      upsert_env "$env_file" "APP_BASE_URL" "http://127.0.0.1:${resolved_port}"
      upsert_env "$env_file" "ALLOWED_ORIGINS" "http://127.0.0.1:${resolved_port}"
    fi
    log_ok "Preserved existing database secrets and updated runtime environment."
  fi

  chown -R 1000:1000 "$INSTALL_DIR/data/uploads"
  chmod 775 "$INSTALL_DIR/data/uploads"

  log_step "[4/7]" "Building & starting containers..."
  docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" up -d --build
  log_info "Waiting for http://127.0.0.1:${resolved_port}/api/v1/health..."
  local attempt=0
  until curl -fsS "http://127.0.0.1:${resolved_port}/api/v1/health" >/dev/null 2>&1; do
    attempt=$((attempt + 1))
    if [[ "$attempt" -ge 45 ]]; then
      docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" logs --tail=60 app
      die "Application health check timed out."
    fi
    sleep 2
  done
  log_ok "Containers healthy (sogand_beauty_app + sogand_beauty_postgres)."

  log_step "[5/7]" "Seeding database & securing owner account..."
  if [[ "$is_upgrade" == false ]]; then
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T app npx tsx prisma/seed.ts
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T \
      -e TARGET_USERNAME="director.sogand" \
      -e TARGET_PASSWORD="$ADMIN_PASS" \
      app npx tsx scripts/reset-admin-password.ts
    log_ok "Seed completed and Owner password rotated for director.sogand."
  elif [[ -n "$ADMIN_PASS" ]]; then
    docker compose -p "$PROJECT_NAME" -f "$INSTALL_DIR/app/docker-compose.prod.yml" --env-file "$env_file" exec -T \
      -e TARGET_USERNAME="director.sogand" \
      -e TARGET_PASSWORD="$ADMIN_PASS" \
      app npx tsx scripts/reset-admin-password.ts
    log_ok "Owner password updated for director.sogand."
  else
    log_ok "Upgrade mode: existing database & owner credentials preserved."
  fi

  log_step "[6/7]" "Configuring Nginx & SSL..."
  if [[ "$NO_NGINX" == false && -n "$DOMAIN" ]]; then
    configure_nginx_and_ssl "$DOMAIN" "$resolved_port"
  else
    log_info "Skipping Nginx/SSL setup (no domain set or --no-nginx passed)."
  fi

  log_step "[7/7]" "Installing sogand CLI & backup schedule..."
  cp "$INSTALL_DIR/app/deploy/sogand-beauty.sh" "$INSTALL_DIR/bin/sogand-beauty.sh"
  chmod 750 "$INSTALL_DIR/bin/sogand-beauty.sh"
  chmod +x "$INSTALL_DIR/app/deploy/backup-db.sh" "$INSTALL_DIR/app/deploy/deploy-ubuntu.sh"
  rm -f /usr/local/bin/sogand-beauty
  ln -sfn "$INSTALL_DIR/bin/sogand-beauty.sh" /usr/local/bin/sogand
  log_ok "CLI installed at /usr/local/bin/sogand"

  if [[ "$NO_BACKUP_CRON" == false ]]; then
    cat > /etc/cron.d/sogand-beauty <<EOF
# Nightly automated backup for Sogand Beauty (PostgreSQL + Uploads at 03:30 AM)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
30 3 * * * root SOGAND_INSTALL_DIR=${INSTALL_DIR} ${INSTALL_DIR}/app/deploy/backup-db.sh >> ${INSTALL_DIR}/logs/backup.log 2>&1
EOF
    chmod 644 /etc/cron.d/sogand-beauty
    log_ok "Nightly backup enabled in /etc/cron.d/sogand-beauty (03:30 AM, 14-day retention)."
  else
    log_info "Nightly backup cron skipped (--no-backup-cron)."
  fi

  load_env_safe "$env_file"
  local final_url="$APP_BASE_URL"
  local ssl_state="Not Configured"
  if [[ -n "$DOMAIN" && -f "/etc/letsencrypt/live/${DOMAIN}/fullchain.pem" ]]; then
    ssl_state="Active (Let's Encrypt)"
  fi

  local stored_pass="${ADMIN_PASS:-${prev_saved_pass:-[UNCHANGED_UPGRADE]}}"
  {
    printf 'INSTALL_DIR=%s\n' "$(quote_sh "$INSTALL_DIR")"
    printf 'INSTALL_DATE=%s\n' "$(quote_sh "$(date -Iseconds)")"
    printf 'DOMAIN=%s\n' "$(quote_sh "${DOMAIN:-none}")"
    printf 'ACCESS_URL=%s\n' "$(quote_sh "$final_url")"
    printf 'LOOPBACK_PORT=%s\n' "$(quote_sh "$resolved_port")"
    printf 'SSL_STATUS=%s\n' "$(quote_sh "$ssl_state")"
    printf 'ADMIN_USERNAME=%s\n' "'director.sogand'"
    printf 'ADMIN_PASSWORD=%s\n' "$(quote_sh "$stored_pass")"
    printf 'PAYA_SETTLE_PIN=%s\n' "$(quote_sh "${PAYA_SETTLE_PIN:-}")"
    printf 'SMS_PROVIDER=%s\n' "$(quote_sh "${SMS_PROVIDER:-console}")"
    printf 'PAYMENT_PROVIDER=%s\n' "$(quote_sh "${PAYMENT_PROVIDER:-mock}")"
  } > "$result_file"
  chmod 600 "$result_file"

  echo ""
  box_top
  box_center "Sogand Beauty Installed Successfully" "$GREEN$BOLD"
  box_mid
  box_kv "Install Dir"   "$INSTALL_DIR"
  box_kv "Access URL"    "$final_url" "$BOLD"
  box_kv "Admin Panel"   "${final_url}/admin-login.html" "$BOLD"
  box_kv "Loopback Port" "127.0.0.1:${resolved_port}"
  box_kv "SSL Status"    "$ssl_state" "$GREEN"
  box_kv "Owner User"    "director.sogand"
  if [[ -n "$ADMIN_PASS" ]]; then
    box_kv "Owner Pass"  "$ADMIN_PASS" "$YELLOW$BOLD"
  else
    box_kv "Owner Pass"  "[Preserved existing password]" "$DIM"
  fi
  box_kv "Paya PIN"      "$PAYA_SETTLE_PIN" "$YELLOW"
  box_kv "SMS / Payment" "${SMS_PROVIDER} / ${PAYMENT_PROVIDER} (via: sudo sogand)"
  box_kv "CLI Menu"      "sudo sogand" "$MAGENTA$BOLD"
  box_kv "Credentials"   "${INSTALL_DIR}/config/install-result.env" "$DIM"
  box_bot
}

main "$@"
