#!/usr/bin/env bash
export LC_ALL="${LC_ALL:-C.UTF-8}"
set -euo pipefail

# ==============================================================================
# Sogand Beauty (Gloss Dream) - Interactive CLI Management Menu
# Command : sogand  (/usr/local/bin/sogand -> bin/sogand-beauty.sh)
# Strictly scoped to project `sogand-beauty` - zero impact on sibling apps.
# ==============================================================================

SELF_PATH="$(readlink -f "${BASH_SOURCE[0]}" 2>/dev/null || realpath "${BASH_SOURCE[0]}")"
SELF_DIR="$(cd "$(dirname "$SELF_PATH")" && pwd)"
if [[ "$(basename "$SELF_DIR")" == "bin" ]]; then
  INSTALL_DIR="$(cd "$SELF_DIR/.." && pwd)"
else
  INSTALL_DIR="${SOGAND_INSTALL_DIR:-/opt/sogand-beauty}"
fi

PROJECT_NAME="sogand-beauty"
APP_DIR="$INSTALL_DIR/app"
ENV_FILE="$INSTALL_DIR/config/.env.production"
RESULT_FILE="$INSTALL_DIR/config/install-result.env"
BACKUP_DIR="$INSTALL_DIR/backups"
UPLOADS_DIR="$INSTALL_DIR/data/uploads"
LOG_DIR="$INSTALL_DIR/logs"
NGINX_AVAIL="/etc/nginx/sites-available/sogand-beauty.conf"
NGINX_ENABLED="/etc/nginx/sites-enabled/sogand-beauty.conf"
CRON_FILE="/etc/cron.d/sogand-beauty"

CYAN='\033[0;36m'
MAGENTA='\033[38;5;205m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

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

menu_head() {
  local text="$1"
  local inner=$((BOX_W - 2))
  printf "${CYAN}│${NC}${DIM}%-${inner}s${NC}${CYAN}│${NC}\n" "  ─ ${text} ─"
}

menu_item() {
  local num="$1" text="$2" color="${3:-$NC}"
  local inner=$((BOX_W - 2))
  local line
  line="$(printf "  %2s) %s" "$num" "$text")"
  printf "${CYAN}│${NC}${color}%-${inner}s${NC}${CYAN}│${NC}\n" "$line"
}

dc() {
  docker compose -p "$PROJECT_NAME" -f "$APP_DIR/docker-compose.prod.yml" --env-file "$ENV_FILE" "$@"
}

pause_key() {
  echo ""
  if [[ -t 0 ]]; then
    read -r -p "  Press Enter to return to menu..." _ || true
  fi
}

require_root() {
  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    echo -e "${RED}[ERR]${NC} Please run with root privileges: sudo sogand" >&2
    exit 1
  fi
}

require_installed() {
  if [[ ! -f "$ENV_FILE" || ! -f "$APP_DIR/docker-compose.prod.yml" ]]; then
    echo -e "${RED}[ERR]${NC} Configuration not found in ${INSTALL_DIR}." >&2
    exit 1
  fi
}

load_env() {
  [[ -f "$ENV_FILE" ]] || return 0
  local line k v
  while IFS= read -r line || [[ -n "$line" ]]; do
    [[ -z "$line" || "$line" =~ ^[[:space:]]*# ]] && continue
    if [[ "$line" =~ ^([A-Za-z_][A-Za-z0-9_]*)=(.*)$ ]]; then
      k="${BASH_REMATCH[1]}"
      v="${BASH_REMATCH[2]}"
      printf -v "$k" '%s' "$v"
      export "$k"
    fi
  done < "$ENV_FILE"
}

upsert_env() {
  local key="$1"
  local val="$2"
  local tmp
  tmp="$(mktemp)"
  if [[ -f "$ENV_FILE" ]]; then
    SOGAND_ENV_K="$key" SOGAND_ENV_V="$val" awk '
      BEGIN { k = ENVIRON["SOGAND_ENV_K"]; v = ENVIRON["SOGAND_ENV_V"]; found = 0 }
      index($0, k "=") == 1 { print k "=" v; found = 1; next }
      { print }
      END { if (!found) print k "=" v }
    ' "$ENV_FILE" > "$tmp"
  else
    printf '%s=%s\n' "$key" "$val" > "$tmp"
  fi
  mv "$tmp" "$ENV_FILE"
  chmod 600 "$ENV_FILE"
}

is_port_owned_by_sogand() {
  local port="$1"
  local mapped
  mapped=$(docker port sogand_beauty_app 4000/tcp 2>/dev/null | sed -n 's/.*:\([0-9]*\)$/\1/p' | head -n 1 || true)
  [[ "$mapped" == "$port" ]]
}

is_port_free() {
  local port="$1"
  is_port_owned_by_sogand "$port" && return 0
  if command -v ss >/dev/null 2>&1; then
    ! ss -tlnH 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${port}$"
    return $?
  elif command -v netstat >/dev/null 2>&1; then
    ! netstat -tln 2>/dev/null | awk '{print $4}' | grep -qE "[:.]${port}$"
    return $?
  fi
  return 0
}

get_ssl_plain() {
  local dom="${APP_BASE_URL#https://}"
  dom="${dom#http://}"
  dom="${dom%%/*}"
  dom="${dom%%:*}"
  local cert="/etc/letsencrypt/live/${dom}/fullchain.pem"
  if [[ -n "$dom" && "$dom" != "127.0.0.1" && -f "$cert" ]]; then
    local end_date end_epoch now_epoch days
    end_date=$(openssl x509 -enddate -noout -in "$cert" 2>/dev/null | cut -d= -f2 || true)
    if [[ -n "$end_date" ]]; then
      end_epoch=$(date -d "$end_date" +%s 2>/dev/null || echo 0)
      now_epoch=$(date +%s)
      days=$(( (end_epoch - now_epoch) / 86400 ))
      echo "Active (${days}d left)"
      return 0
    fi
  fi
  echo "Not Configured"
}

print_status_header() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  local app_txt="● stopped" app_col="$RED"
  local db_txt="● down" db_col="$RED"

  if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx 'sogand_beauty_app'; then
    if curl -fsS --max-time 2 "http://127.0.0.1:${port}/api/v1/health" >/dev/null 2>&1; then
      app_txt="● running (healthy)"
      app_col="$GREEN"
    else
      app_txt="● starting"
      app_col="$YELLOW"
    fi
  fi

  local pg_health
  pg_health=$(docker inspect -f '{{.State.Health.Status}}' sogand_beauty_postgres 2>/dev/null || echo "down")
  if [[ "$pg_health" == "healthy" ]]; then
    db_txt="● healthy"
    db_col="$GREEN"
  fi

  local disk_usage
  disk_usage=$(du -sh "$INSTALL_DIR" 2>/dev/null | awk '{print $1}' || echo "-")

  local ssl_txt ssl_col="$YELLOW"
  ssl_txt="$(get_ssl_plain)"
  [[ "$ssl_txt" == Active* ]] && ssl_col="$GREEN"

  local pay_extra=""
  if [[ "${PAYMENT_PROVIDER:-mock}" == "zarinpal" ]]; then
    [[ "${ZARINPAL_SANDBOX:-false}" == "true" ]] && pay_extra=" (Sandbox)" || pay_extra=" (Live)"
  elif [[ "${PAYMENT_PROVIDER:-mock}" == "zibal" ]]; then
    [[ "${ZIBAL_MERCHANT:-}" == "zibal" ]] && pay_extra=" (Sandbox)" || pay_extra=" (Live)"
  fi

  local backup_count=0 latest_backup="none"
  if [[ -d "$BACKUP_DIR" ]]; then
    backup_count=$(find "$BACKUP_DIR" -maxdepth 1 -type f -name "sogand_beauty_db_*.sql.gz" 2>/dev/null | wc -l | tr -d ' ')
    local latest_file
    latest_file=$(ls -1t "$BACKUP_DIR"/sogand_beauty_db_*.sql.gz 2>/dev/null | head -n 1 || true)
    [[ -n "$latest_file" ]] && latest_backup="$(basename "$latest_file")"
  fi

  [[ -t 1 ]] && clear 2>/dev/null || true
  box_top
  box_center "Sogand Beauty CLI Manager (sogand)" "$MAGENTA$BOLD"
  box_mid
  box_kv "App Status"    "$app_txt" "$app_col"
  box_kv "Database"      "$db_txt" "$db_col"
  box_kv "Access URL"    "${APP_BASE_URL:-http://127.0.0.1:${port}}" "$BOLD"
  box_kv "SSL Cert"      "$ssl_txt" "$ssl_col"
  box_kv "Loopback Port" "127.0.0.1:${port}"
  box_kv "Install Dir"   "${INSTALL_DIR} (${disk_usage})"
  box_kv "SMS / Payment" "${SMS_PROVIDER:-console} / ${PAYMENT_PROVIDER:-mock}${pay_extra}" "$CYAN"
  box_kv "Backups"       "${backup_count} archive(s) (latest: ${latest_backup})"
  box_bot
}

cmd_status() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  echo -e "\n${CYAN}[1/4] Isolated Containers (project: sogand-beauty):${NC}"
  dc ps
  echo -e "\n${CYAN}[2/4] Live Health Check (http://127.0.0.1:${port}/api/v1/health):${NC}"
  curl -fsS "http://127.0.0.1:${port}/api/v1/health" 2>/dev/null || echo '{"ok":false,"status":"unreachable"}'
  echo ""
  echo -e "\n${CYAN}[3/4] Container Resource Usage:${NC}"
  docker stats --no-stream sogand_beauty_app sogand_beauty_postgres 2>/dev/null || true
  echo -e "\n${CYAN}[4/4] Isolated Disk Footprint:${NC}"
  du -sh "$INSTALL_DIR" "$UPLOADS_DIR" "$BACKUP_DIR" 2>/dev/null || true
}

cmd_service_control() {
  echo ""
  echo -e "  ${CYAN}${BOLD}Service Control (sogand-beauty)${NC}"
  echo "  1) Start stack"
  echo "  2) Stop stack"
  echo "  3) Restart stack"
  echo "  0) Back"
  read -r -p "  Select [0-3]: " c
  case "$c" in
    1) dc up -d && echo -e "  ${GREEN}[OK]${NC} Stack started." ;;
    2) dc stop && echo -e "  ${YELLOW}[OK]${NC} Stack stopped." ;;
    3) dc restart && echo -e "  ${GREEN}[OK]${NC} Stack restarted." ;;
    *) return 0 ;;
  esac
}

cmd_update() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  echo -e "\n${CYAN}[1/4]${NC} Creating pre-update backup..."
  SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh" || true

  if [[ -d "$APP_DIR/.git" ]]; then
    echo -e "${CYAN}[2/4]${NC} Pulling latest commits..."
    git -C "$APP_DIR" pull --ff-only
  else
    echo -e "${CYAN}[2/4]${NC} Non-git directory detected; skipping git pull."
  fi

  echo -e "${CYAN}[3/4]${NC} Rebuilding image & applying Prisma migrations..."
  dc up -d --build

  echo -e "${CYAN}[4/4]${NC} Verifying /api/v1/health..."
  local i=0
  until curl -fsS "http://127.0.0.1:${port}/api/v1/health" >/dev/null 2>&1; do
    i=$((i + 1))
    [[ "$i" -ge 45 ]] && { echo -e "  ${RED}[ERR]${NC} Health check timed out after update."; return 1; }
    sleep 2
  done
  echo -e "  ${GREEN}[OK]${NC} Sogand Beauty updated and healthy."
}

cmd_logs() {
  local sub="${1:-menu}"
  if [[ "$sub" == "menu" ]]; then
    echo ""
    echo -e "  ${CYAN}${BOLD}Live Logs (Ctrl+C to exit tail)${NC}"
    echo "  1) App logs (sogand_beauty_app)"
    echo "  2) Database logs (sogand_beauty_postgres)"
    echo "  3) Install & backup logs"
    echo "  4) Nginx logs"
    echo "  0) Back"
    read -r -p "  Select [0-4]: " c
    case "$c" in
      1) dc logs -f --tail=100 app ;;
      2) dc logs -f --tail=100 postgres ;;
      3) tail -n 80 "$LOG_DIR"/*.log 2>/dev/null || echo "  No log files found yet." ;;
      4) tail -n 80 /var/log/nginx/error.log /var/log/nginx/access.log 2>/dev/null || true ;;
      *) return 0 ;;
    esac
  else
    dc logs -f --tail=100 app
  fi
}

cmd_backup_restore() {
  local action="${1:-menu}"
  load_env
  if [[ "$action" == "backup" ]]; then
    SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh"
    return 0
  elif [[ "$action" == "restore" ]]; then
    action="2"
  fi

  if [[ "$action" == "menu" ]]; then
    echo ""
    echo -e "  ${CYAN}${BOLD}Backup & Restore${NC}"
    echo "  1) Run immediate backup (PostgreSQL + Uploads)"
    echo "  2) List backups & restore database"
    echo "  3) View / toggle nightly backup cron (/etc/cron.d/sogand-beauty)"
    echo "  0) Back"
    read -r -p "  Select [0-3]: " action
  fi

  case "$action" in
    1)
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh"
      ;;
    2)
      local files=()
      mapfile -t files < <(ls -1t "$BACKUP_DIR"/sogand_beauty_db_*.sql.gz 2>/dev/null || true)
      if [[ ${#files[@]} -eq 0 ]]; then
        echo -e "  ${YELLOW}[WARN]${NC} No database backups found in ${BACKUP_DIR}."
        return 0
      fi
      echo -e "\n  ${CYAN}Available Database Backups:${NC}"
      local idx=1
      for f in "${files[@]}"; do
        echo "  $idx) $(basename "$f") ($(du -h "$f" | awk '{print $1}'))"
        idx=$((idx + 1))
      done
      read -r -p "  Select backup number to restore (0 to cancel): " pick
      [[ -z "$pick" || "$pick" == "0" ]] && return 0
      local target="${files[$((pick - 1))]:-}"
      [[ ! -f "$target" ]] && { echo -e "  ${RED}[ERR]${NC} Invalid selection."; return 1; }
      read -r -p "  Type RESTORE to overwrite current DB with $(basename "$target"): " confirm
      [[ "$confirm" != "RESTORE" ]] && { echo "  Cancelled."; return 0; }
      echo -e "  ${CYAN}[INFO]${NC} Creating pre-restore safety snapshot..."
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh" || true
      echo -e "  ${CYAN}[INFO]${NC} Restoring database..."
      gunzip -c "$target" | docker exec -i sogand_beauty_postgres psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}"
      dc restart app
      echo -e "  ${GREEN}[OK]${NC} Database restored successfully."
      ;;
    3)
      if [[ -f "$CRON_FILE" ]]; then
        echo -e "  ${GREEN}[OK]${NC} Nightly cron is currently ENABLED:"
        cat "$CRON_FILE"
        read -r -p "  Disable nightly cron? [y/N]: " ans
        [[ "$ans" =~ ^[Yy]$ ]] && rm -f "$CRON_FILE" && echo -e "  ${YELLOW}[OK]${NC} Disabled."
      else
        echo -e "  ${YELLOW}[WARN]${NC} Nightly cron is currently DISABLED."
        read -r -p "  Enable nightly backup at 03:30 AM? [Y/n]: " ans
        if [[ ! "$ans" =~ ^[Nn]$ ]]; then
          cat > "$CRON_FILE" <<EOF
# Nightly automated backup for Sogand Beauty (PostgreSQL + Uploads at 03:30 AM)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
30 3 * * * root SOGAND_INSTALL_DIR=${INSTALL_DIR} ${APP_DIR}/deploy/backup-db.sh >> ${LOG_DIR}/backup.log 2>&1
EOF
          chmod 644 "$CRON_FILE"
          echo -e "  ${GREEN}[OK]${NC} Enabled nightly backup at 03:30 AM."
        fi
      fi
      ;;
  esac
}

cmd_sms_config() {
  load_env
  echo ""
  echo -e "  ${CYAN}${BOLD}SMS Panel Configuration (Active: ${SMS_PROVIDER:-console})${NC}"
  echo "  1) Kavenegar (Lookup API)"
  echo "  2) SMS.ir (Verify v1)"
  echo "  3) Console Simulator (Dev / No carrier cost)"
  echo "  4) Send live test SMS using current active provider"
  echo "  0) Back"
  read -r -p "  Select [0-4]: " c
  case "$c" in
    1)
      read -r -p "  KAVENEGAR_API_KEY: " key
      read -r -p "  OTP template name [${SMS_TEMPLATE_OTP:-sogand-otp}]: " tpl_otp
      upsert_env "SMS_PROVIDER" "kavenegar"
      [[ -n "$key" ]] && upsert_env "KAVENEGAR_API_KEY" "$key"
      upsert_env "SMS_TEMPLATE_OTP" "${tpl_otp:-${SMS_TEMPLATE_OTP:-sogand-otp}}"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Kavenegar SMS configuration applied."
      ;;
    2)
      read -r -p "  SMSIR_API_KEY: " key
      read -r -p "  Numeric OTP template ID (SMSIR_TEMPLATE_OTP): " tpl_otp
      upsert_env "SMS_PROVIDER" "smsir"
      [[ -n "$key" ]] && upsert_env "SMSIR_API_KEY" "$key"
      [[ -n "$tpl_otp" ]] && upsert_env "SMSIR_TEMPLATE_OTP" "$tpl_otp"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} SMS.ir configuration applied."
      ;;
    3)
      upsert_env "SMS_PROVIDER" "console"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Console simulator mode active."
      ;;
    4)
      read -r -p "  Target Iranian mobile (e.g. 09123456789): " mob
      [[ -z "$mob" ]] && return 0
      dc exec -T app node -e "import('./dist/lib/sms/sms.service.js').then(async ({SmsService})=>{const r=await SmsService.sendTestSms(process.argv[1]); console.log(JSON.stringify(r.result));})" "$mob"
      ;;
    *) return 0 ;;
  esac
}

cmd_payment_config() {
  load_env
  echo ""
  echo -e "  ${CYAN}${BOLD}Payment Gateway Configuration (Active: ${PAYMENT_PROVIDER:-mock})${NC}"
  echo "  1) ZarinPal (REST v4 Live / Sandbox)"
  echo "  2) Zibal (v1 Live / Sandbox)"
  echo "  3) Mock Shaparak Simulator (Local test gateway)"
  echo "  0) Back"
  read -r -p "  Select [0-3]: " c
  case "$c" in
    1)
      read -r -p "  ZarinPal Merchant ID (36-char UUID): " mid
      read -r -p "  Enable Sandbox mode? [y/N]: " sb
      upsert_env "PAYMENT_PROVIDER" "zarinpal"
      [[ -n "$mid" ]] && upsert_env "ZARINPAL_MERCHANT_ID" "$mid"
      [[ "$sb" =~ ^[Yy]$ ]] && upsert_env "ZARINPAL_SANDBOX" "true" || upsert_env "ZARINPAL_SANDBOX" "false"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} ZarinPal gateway configuration applied."
      ;;
    2)
      read -r -p "  Zibal Merchant code (or 'zibal' for sandbox): " zid
      upsert_env "PAYMENT_PROVIDER" "zibal"
      [[ -n "$zid" ]] && upsert_env "ZIBAL_MERCHANT" "$zid"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Zibal gateway configuration applied."
      ;;
    3)
      upsert_env "PAYMENT_PROVIDER" "mock"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Mock Shaparak gateway mode active."
      ;;
    *) return 0 ;;
  esac
}

cmd_security_menu() {
  load_env
  echo ""
  echo -e "  ${CYAN}${BOLD}Security, Passwords & Audit Trail${NC}"
  echo "  1) Reset / rotate staff password (default: director.sogand)"
  echo "  2) Rotate Paya batch settlement PIN (PAYA_SETTLE_PIN)"
  echo "  3) View last 15 SecurityAuditLog entries"
  echo "  0) Back"
  read -r -p "  Select [0-3]: " c
  case "$c" in
    1)
      read -r -p "  Staff username [director.sogand]: " uname
      uname="${uname:-director.sogand}"
      read -r -s -p "  New password (min 8 chars): " npass; echo ""
      [[ ${#npass} -lt 8 ]] && { echo -e "  ${RED}[ERR]${NC} Password must be at least 8 characters."; return 1; }
      dc exec -T -e TARGET_USERNAME="$uname" -e TARGET_PASSWORD="$npass" app npx tsx scripts/reset-admin-password.ts
      ;;
    2)
      read -r -p "  New Paya PIN (e.g. 6 digits): " npin
      [[ -z "$npin" ]] && return 0
      upsert_env "PAYA_SETTLE_PIN" "$npin"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} PAYA_SETTLE_PIN updated."
      ;;
    3)
      docker exec sogand_beauty_postgres psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" -c \
        "SELECT \"createdAt\"::timestamp(0) AS at, \"actorName\" AS actor, \"target\", left(\"action\", 60) AS summary FROM \"SecurityAuditLog\" ORDER BY \"createdAt\" DESC LIMIT 15;"
      ;;
    *) return 0 ;;
  esac
}

open_firewall_http() {
  # Ensure ufw (if active) permits HTTP/HTTPS so Certbot ACME challenges and the
  # public site are reachable; a silently-blocking firewall is a common cause of
  # failed Let's Encrypt issuance.
  if command -v ufw >/dev/null 2>&1 && ufw status 2>/dev/null | grep -qi '^Status: active'; then
    ufw allow 80/tcp  >/dev/null 2>&1 || true
    ufw allow 443/tcp >/dev/null 2>&1 || true
    ufw reload        >/dev/null 2>&1 || true
    echo -e "  ${GREEN}[OK]${NC} Firewall ports 80/443 opened for Nginx + Certbot."
  fi
}

write_isolated_nginx() {
  local dom="$1"
  local port="$2"
  local f
  if [[ -d /etc/nginx/sites-enabled ]]; then
    for f in /etc/nginx/sites-enabled/*; do
      [[ -e "$f" ]] || continue
      [[ "$(basename "$f")" == "sogand-beauty.conf" ]] && continue
      if grep -E "^\s*server_name\b" "$f" 2>/dev/null | grep -qE "(^|[[:space:]])${dom//./\\.}([[:space:]]|;|$)"; then
        echo -e "  ${RED}[ERR]${NC} Domain collision: ${dom} is already used in ${f}."
        return 1
      fi
    done
  fi

  local bak=""
  [[ -f "$NGINX_AVAIL" ]] && { bak="$(mktemp)"; cp -a "$NGINX_AVAIL" "$bak"; }
  cat > "$NGINX_AVAIL" <<EOF
server {
    listen 80;
    listen [::]:80;
    server_name ${dom};
    client_max_body_size 15M;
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
    }
}
EOF
  ln -sfn "$NGINX_AVAIL" "$NGINX_ENABLED"
  if ! nginx -t >/dev/null 2>&1; then
    [[ -n "$bak" && -f "$bak" ]] && mv "$bak" "$NGINX_AVAIL" || rm -f "$NGINX_ENABLED" "$NGINX_AVAIL"
    echo -e "  ${RED}[ERR]${NC} nginx -t failed; rolled back sogand-beauty.conf safely."
    return 1
  fi
  [[ -n "$bak" ]] && rm -f "$bak"
  systemctl reload nginx
}

cmd_ssl_domain_menu() {
  local mode="${1:-menu}"
  load_env
  local port="${APP_HOST_PORT:-4000}"

  if [[ "$mode" == "issue_ssl" ]]; then
    mode="1"
  else
    echo ""
    echo -e "  ${CYAN}${BOLD}Domain, Loopback Port & SSL (Current port: ${port})${NC}"
    echo "  1) Issue Let's Encrypt SSL certificate (with DNS check)"
    echo "  2) Renew / dry-run SSL auto-renewal & inspect expiry"
    echo "  3) Change domain & write isolated Nginx vhost"
    echo "  4) Change internal loopback port (ss -tln check)"
    echo "  0) Back"
    read -r -p "  Select [0-4]: " mode
  fi

  case "$mode" in
    1)
      local def_dom="${APP_BASE_URL#https://}"; def_dom="${def_dom#http://}"; def_dom="${def_dom%%/*}"; def_dom="${def_dom%%:*}"
      [[ "$def_dom" == "127.0.0.1" ]] && def_dom=""
      read -r -p "  Domain name [${def_dom}]: " dom
      dom="${dom:-$def_dom}"
      dom="${dom#https://}"; dom="${dom#http://}"; dom="${dom%%/*}"
      [[ -z "$dom" ]] && { echo -e "  ${RED}[ERR]${NC} Invalid domain."; return 1; }

      if ! command -v nginx >/dev/null 2>&1; then
        apt-get update -qq && apt-get install -y -qq nginx && systemctl enable --now nginx
      fi
      if [[ ! -f "$NGINX_AVAIL" ]] || ! grep -qE "\b${dom//./\\.}\b" "$NGINX_AVAIL"; then
        write_isolated_nginx "$dom" "$port" || return 1
      fi
      if ! command -v certbot >/dev/null 2>&1; then
        apt-get update -qq && apt-get install -y -qq certbot python3-certbot-nginx
      fi
      open_firewall_http

      local srv_ip dom_ips
      srv_ip=$(curl -4fsSL --max-time 5 https://api.ipify.org 2>/dev/null || true)
      dom_ips=$(getent ahostsv4 "$dom" 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' ' || true)
      if [[ -n "$srv_ip" ]] && ! echo "$dom_ips" | grep -qFw "$srv_ip"; then
        echo -e "  ${YELLOW}[WARN]${NC} DNS A record (${dom_ips:-none}) does not match server IP (${srv_ip})."
        read -r -p "  Continue Certbot anyway? [y/N]: " ans
        [[ "$ans" =~ ^[Yy]$ ]] || return 0
      fi

      read -r -p "  SSL renewal email (Enter to skip): " em
      local email_args=(--register-unsafely-without-email)
      [[ -n "$em" ]] && email_args=(--email "$em")
      certbot --nginx -d "$dom" --redirect --non-interactive --agree-tos "${email_args[@]}"
      systemctl enable --now certbot.timer >/dev/null 2>&1 || true
      upsert_env "APP_BASE_URL" "https://${dom}"
      upsert_env "ALLOWED_ORIGINS" "https://${dom}"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} SSL enabled and APP_BASE_URL updated to https://${dom}."
      ;;
    2)
      certbot renew --dry-run
      local dom="${APP_BASE_URL#https://}"; dom="${dom#http://}"; dom="${dom%%/*}"
      [[ -f "/etc/letsencrypt/live/${dom}/fullchain.pem" ]] && openssl x509 -dates -noout -in "/etc/letsencrypt/live/${dom}/fullchain.pem"
      ;;
    3)
      read -r -p "  New domain (e.g. beauty.example.com): " ndom
      ndom="${ndom#https://}"; ndom="${ndom#http://}"; ndom="${ndom%%/*}"
      [[ -z "$ndom" ]] && return 0
      write_isolated_nginx "$ndom" "$port" || return 1
      upsert_env "APP_BASE_URL" "http://${ndom}"
      upsert_env "ALLOWED_ORIGINS" "https://${ndom},http://${ndom}"
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Nginx updated for ${ndom}. Run option 1 to issue SSL."
      ;;
    4)
      read -r -p "  New loopback port (4000-4999): " nport
      [[ ! "$nport" =~ ^[0-9]+$ ]] && { echo -e "  ${RED}[ERR]${NC} Invalid port."; return 1; }
      is_port_free "$nport" || { echo -e "  ${RED}[ERR]${NC} Port ${nport} is already occupied."; return 1; }
      upsert_env "APP_HOST_PORT" "$nport"
      if [[ -f "$NGINX_AVAIL" ]]; then
        sed -i -E "s|proxy_pass http://127\.0\.0\.1:[0-9]+;|proxy_pass http://127.0.0.1:${nport};|g" "$NGINX_AVAIL"
        nginx -t && systemctl reload nginx
      fi
      dc up -d --force-recreate app
      echo -e "  ${GREEN}[OK]${NC} Loopback port switched to 127.0.0.1:${nport}."
      ;;
    *) return 0 ;;
  esac
}

cmd_show_summary() {
  if [[ ! -f "$RESULT_FILE" ]]; then
    echo -e "  ${YELLOW}[WARN]${NC} Summary file not found (${RESULT_FILE})."
    return 0
  fi
  echo -e "\n  ${CYAN}${BOLD}Install Summary (${RESULT_FILE}):${NC}"
  grep -v -E "^(ADMIN_PASSWORD|PAYA_SETTLE_PIN)=" "$RESULT_FILE" | sed 's/^/  /'
  echo "  ADMIN_PASSWORD=********"
  echo "  PAYA_SETTLE_PIN=******"
  read -r -p "  Reveal stored password and PIN? [y/N]: " rev
  if [[ "$rev" =~ ^[Yy]$ ]]; then
    echo -e "  ${YELLOW}--- Credentials ---${NC}"
    grep -E "^(ADMIN_PASSWORD|PAYA_SETTLE_PIN)=" "$RESULT_FILE" | sed 's/^/  /'
  fi
}

cmd_uninstall() {
  echo ""
  echo -e "  ${RED}${BOLD}WARNING: Surgical Isolated Uninstall (sogand-beauty)${NC}"
  echo "  Sibling projects, containers, and unrelated Nginx sites will NOT be touched."
  read -r -p "  Type 'DELETE SOGAND-BEAUTY' to confirm: " confirm
  [[ "$confirm" != "DELETE SOGAND-BEAUTY" ]] && { echo "  Uninstall cancelled."; return 0; }

  read -r -p "  Also delete PostgreSQL volume (sogand_beauty_pg_data) and backups? [y/N]: " del_data

  if [[ -f "$APP_DIR/docker-compose.prod.yml" && -f "$ENV_FILE" ]]; then
    if [[ "$del_data" =~ ^[Yy]$ ]]; then
      dc down -v --rmi local || true
    else
      dc down --rmi local || true
    fi
  fi

  if [[ -f "$NGINX_AVAIL" || -L "$NGINX_ENABLED" ]]; then
    rm -f "$NGINX_ENABLED" "$NGINX_AVAIL"
    nginx -t >/dev/null 2>&1 && systemctl reload nginx || true
  fi

  rm -f "$CRON_FILE" /usr/local/bin/sogand /usr/local/bin/sogand-beauty
  if [[ "$del_data" =~ ^[Yy]$ ]]; then
    rm -rf "$INSTALL_DIR"
  else
    rm -rf "$APP_DIR" "$INSTALL_DIR/config" "$INSTALL_DIR/bin" "$LOG_DIR"
    echo -e "  ${YELLOW}[OK]${NC} Preserved backups & uploads in ${INSTALL_DIR}."
  fi
  echo -e "  ${GREEN}[OK]${NC} Sogand Beauty completely removed."
  exit 0
}

show_cli_help() {
  cat <<'EOF'
Sogand Beauty CLI Manager (sogand)

Usage:
  sudo sogand              Launch interactive management menu
  sudo sogand <command>

Commands:
  status        Show container status, live API health, resource usage & disk space
  start         Start isolated sogand-beauty stack
  stop          Stop isolated sogand-beauty stack
  restart       Restart isolated sogand-beauty stack
  logs          Follow live application logs
  health        Query /api/v1/health endpoint
  backup        Run instant database + uploads backup
  restore       Interactive restore from backup archive
  update        Backup DB, pull updates, rebuild & run migrations
  ssl           Launch SSL / Certbot issuance wizard
  uninstall     Surgical isolated uninstall
  --help        Show this help message
EOF
}

interactive_loop() {
  while true; do
    print_status_header
    box_top
    box_center "Management Menu  ·  sudo sogand" "$MAGENTA$BOLD"
    box_mid
    menu_head "Operations"
    menu_item 1 "Status & Resource Health"
    menu_item 2 "Service Control  (Start / Stop / Restart)"
    menu_item 3 "Safe Update  (Backup -> Pull -> Rebuild -> Migrate)"
    menu_item 4 "Live Logs  (App / Postgres / System / Nginx)"
    box_mid
    menu_head "Data & Integrations"
    menu_item 5 "Backup & Restore  (PostgreSQL + Uploads)"
    menu_item 6 "SMS Panel  (Kavenegar / SMS.ir / Console)"
    menu_item 7 "Payment Gateway  (ZarinPal / Zibal / Mock)"
    box_mid
    menu_head "Security & Network"
    menu_item 8 "Security, Passwords, Paya PIN & Audit"
    menu_item 9 "Domain, Port, Nginx & Let's Encrypt SSL"
    box_mid
    menu_head "System"
    menu_item 10 "Show Install Summary"
    menu_item 11 "Clean Surgical Uninstall" "$RED"
    menu_item 0 "Exit"
    box_bot
    echo ""
    read -r -p "  Select option [0-11]: " choice || break
    case "$choice" in
      1)  cmd_status; pause_key ;;
      2)  cmd_service_control; pause_key ;;
      3)  cmd_update; pause_key ;;
      4)  cmd_logs menu ;;
      5)  cmd_backup_restore menu; pause_key ;;
      6)  cmd_sms_config; pause_key ;;
      7)  cmd_payment_config; pause_key ;;
      8)  cmd_security_menu; pause_key ;;
      9)  cmd_ssl_domain_menu menu; pause_key ;;
      10) cmd_show_summary; pause_key ;;
      11) cmd_uninstall ;;
      0)  exit 0 ;;
      *)  echo -e "  ${RED}[ERR]${NC} Invalid selection."; sleep 1 ;;
    esac
  done
}

main() {
  local sub="${1:-}"
  case "$sub" in
    -h|--help|help) show_cli_help; exit 0 ;;
  esac

  require_root
  require_installed

  case "$sub" in
    "")          interactive_loop ;;
    status)      cmd_status ;;
    health)      load_env; curl -fsS "http://127.0.0.1:${APP_HOST_PORT:-4000}/api/v1/health"; echo "" ;;
    start)       dc up -d ;;
    stop)        dc stop ;;
    restart)     dc restart ;;
    logs)        cmd_logs follow ;;
    backup)      cmd_backup_restore backup ;;
    restore)     cmd_backup_restore restore ;;
    update)      cmd_update ;;
    ssl)         cmd_ssl_domain_menu issue_ssl ;;
    uninstall)   cmd_uninstall ;;
    *)           echo -e "${RED}[ERR]${NC} Unknown command: ${sub}"; show_cli_help; exit 1 ;;
  esac
}

main "$@"
