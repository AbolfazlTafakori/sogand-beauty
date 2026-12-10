#!/usr/bin/env bash
set -euo pipefail

# ==============================================================================
# Sogand Beauty (Gloss Dream) — Interactive CLI Management Menu
# Command: sogand-beauty  (/usr/local/bin/sogand-beauty -> bin/sogand-beauty.sh)
# Strictly scoped to project `sogand-beauty` — zero impact on sibling apps.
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

PINK='\033[38;5;205m'
CYAN='\033[0;36m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BOLD='\033[1m'
DIM='\033[2m'
NC='\033[0m'

dc() {
  docker compose -p "$PROJECT_NAME" -f "$APP_DIR/docker-compose.prod.yml" --env-file "$ENV_FILE" "$@"
}

pause_key() {
  echo ""
  if [[ -t 0 ]]; then
    read -r -p "برای بازگشت به منو کلید Enter را بزنید..." _ || true
  fi
}

require_root() {
  if [[ "${EUID:-$(id -u)}" -ne 0 ]]; then
    echo -e "${RED}✖ لطفاً با دسترسی root یا sudo اجرا کنید: sudo sogand-beauty${NC}" >&2
    exit 1
  fi
}

require_installed() {
  if [[ ! -f "$ENV_FILE" || ! -f "$APP_DIR/docker-compose.prod.yml" ]]; then
    echo -e "${RED}✖ فایل پیکربندی در ${INSTALL_DIR} یافت نشد.${NC}" >&2
    exit 1
  fi
}

load_env() {
  set -a
  # shellcheck disable=SC1090
  source "$ENV_FILE"
  set +a
}

upsert_env() {
  local key="$1"
  local val="$2"
  local escaped
  escaped=$(printf '%s\n' "$val" | sed -e 's/[&\\/]/\\&/g')
  if grep -qE "^${key}=" "$ENV_FILE" 2>/dev/null; then
    sed -i "s|^${key}=.*|${key}=${escaped}|" "$ENV_FILE"
  else
    echo "${key}=${val}" >> "$ENV_FILE"
  fi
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

get_ssl_summary() {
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
      echo -e "${GREEN}Active (${days} روز باقی‌مانده)${NC}"
      return 0
    fi
  fi
  echo -e "${YELLOW}Not Configured${NC}"
}

print_status_header() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  local app_state="${RED}STOPPED${NC}"
  local db_state="${RED}DOWN${NC}"

  if docker ps --format '{{.Names}}' 2>/dev/null | grep -qx 'sogand_beauty_app'; then
    if curl -fsS --max-time 2 "http://127.0.0.1:${port}/api/v1/health" >/dev/null 2>&1; then
      app_state="${GREEN}RUNNING (Healthy)${NC}"
    else
      app_state="${YELLOW}RUNNING (Starting)${NC}"
    fi
  fi

  local pg_health
  pg_health=$(docker inspect -f '{{.State.Health.Status}}' sogand_beauty_postgres 2>/dev/null || echo "down")
  [[ "$pg_health" == "healthy" ]] && db_state="${GREEN}HEALTHY${NC}"

  local disk_usage="0"
  disk_usage=$(du -sh "$INSTALL_DIR" 2>/dev/null | awk '{print $1}' || echo "-")

  local pay_extra=""
  if [[ "${PAYMENT_PROVIDER:-mock}" == "zarinpal" ]]; then
    [[ "${ZARINPAL_SANDBOX:-false}" == "true" ]] && pay_extra=" (Sandbox)" || pay_extra=" (Live)"
  elif [[ "${PAYMENT_PROVIDER:-mock}" == "zibal" ]]; then
    [[ "${ZIBAL_MERCHANT:-}" == "zibal" ]] && pay_extra=" (Sandbox)" || pay_extra=" (Live)"
  fi

  local backup_count=0 latest_backup="ندارد"
  if [[ -d "$BACKUP_DIR" ]]; then
    backup_count=$(find "$BACKUP_DIR" -maxdepth 1 -type f -name "sogand_beauty_db_*.sql.gz" 2>/dev/null | wc -l | tr -d ' ')
    local latest_file
    latest_file=$(ls -1t "$BACKUP_DIR"/sogand_beauty_db_*.sql.gz 2>/dev/null | head -n 1 || true)
    [[ -n "$latest_file" ]] && latest_backup="$(basename "$latest_file")"
  fi

  [[ -t 1 ]] && clear 2>/dev/null || true
  echo -e "${PINK}╔════════════════════════════════════════════════════════════════════════╗${NC}"
  echo -e "${PINK}║${NC}  ${BOLD}🌸 Sogand Beauty (Gloss Dream) — پنل مدیریت سرور (sogand-beauty)${NC}     ${PINK}║${NC}"
  echo -e "${PINK}╠════════════════════════════════════════════════════════════════════════╣${NC}"
  echo -e "${PINK}║${NC}  App: ${app_state}  |  PostgreSQL: ${db_state}"
  echo -e "${PINK}║${NC}  URL: ${BOLD}${APP_BASE_URL:-http://127.0.0.1:${port}}${NC}  |  SSL: $(get_ssl_summary)"
  echo -e "${PINK}║${NC}  Dir: ${INSTALL_DIR} (${disk_usage})  |  Loopback Port: 127.0.0.1:${port}"
  echo -e "${PINK}║${NC}  SMS: ${CYAN}${SMS_PROVIDER:-console}${NC}  |  Payment: ${CYAN}${PAYMENT_PROVIDER:-mock}${pay_extra}${NC}"
  echo -e "${PINK}║${NC}  Backups: ${backup_count} عدد (آخرین: ${latest_backup})"
  echo -e "${PINK}╚════════════════════════════════════════════════════════════════════════╝${NC}"
}

cmd_status() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  echo -e "\n${CYAN}▶ کانتینرهای ایزوله sogand-beauty:${NC}"
  dc ps
  echo -e "\n${CYAN}▶ سلامت لحظه‌ای API (/api/v1/health):${NC}"
  curl -fsS "http://127.0.0.1:${port}/api/v1/health" 2>/dev/null || echo '{"ok":false,"status":"unreachable"}'
  echo ""
  echo -e "\n${CYAN}▶ مصرف منابع کانتینرها:${NC}"
  docker stats --no-stream sogand_beauty_app sogand_beauty_postgres 2>/dev/null || true
  echo -e "\n${CYAN}▶ فضای دیسک ایزوله:${NC}"
  du -sh "$INSTALL_DIR" "$UPLOADS_DIR" "$BACKUP_DIR" 2>/dev/null || true
}

cmd_service_control() {
  echo -e "\n${CYAN}مدیریت سرویس‌های sogand-beauty:${NC}"
  echo "  1) Start (شروع سرویس‌ها)"
  echo "  2) Stop (توقف ایمن سرویس‌ها)"
  echo "  3) Restart (ری‌استارت سرویس‌ها)"
  echo "  0) بازگشت"
  read -r -p "انتخاب [0-3]: " c
  case "$c" in
    1) dc up -d ;;
    2) dc stop ;;
    3) dc restart ;;
    *) return 0 ;;
  esac
}

cmd_update() {
  load_env
  local port="${APP_HOST_PORT:-4000}"
  echo -e "${CYAN}▶ گرفتن بکاپ احتیاطی پیش از به‌روزرسانی...${NC}"
  SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh" || true
  if [[ -d "$APP_DIR/.git" ]]; then
    echo -e "${CYAN}▶ دریافت آخرین کد از مخزن Git...${NC}"
    git -C "$APP_DIR" pull --ff-only
  fi
  echo -e "${CYAN}▶ بازسازی ایمیج و اعمال مایگریشن‌های Prisma...${NC}"
  dc up -d --build
  local i=0
  until curl -fsS "http://127.0.0.1:${port}/api/v1/health" >/dev/null 2>&1; do
    i=$((i + 1))
    [[ "$i" -ge 40 ]] && { echo -e "${RED}✖ تایم‌اوت سلامت پس از آپدیت${NC}"; return 1; }
    sleep 2
  done
  echo -e "${GREEN}✔ سامانه با موفقیت به‌روزرسانی شد و سالم است.${NC}"
}

cmd_logs() {
  local sub="${1:-menu}"
  if [[ "$sub" == "menu" ]]; then
    echo -e "\n${CYAN}انتخاب لاگ (برای خروج Ctrl+C بزنید):${NC}"
    echo "  1) لاگ اپلیکیشن (sogand_beauty_app)"
    echo "  2) لاگ دیتابیس (sogand_beauty_postgres)"
    echo "  3) لاگ نصب و بکاپ"
    echo "  4) لاگ Nginx"
    echo "  0) بازگشت"
    read -r -p "انتخاب: " c
    case "$c" in
      1) dc logs -f --tail=100 app ;;
      2) dc logs -f --tail=100 postgres ;;
      3) tail -n 80 "$LOG_DIR"/*.log 2>/dev/null || echo "لاگی ثبت نشده است." ;;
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
    echo -e "\n${CYAN}بکاپ و بازیابی اطلاعات:${NC}"
    echo "  1) تهیه بکاپ فوری (دیتابیس + فایل‌های آپلود)"
    echo "  2) لیست بکاپ‌ها و بازیابی ایمن دیتابیس (Restore)"
    echo "  3) مشاهده / تغییر وضعیت بکاپ شبانه (/etc/cron.d/sogand-beauty)"
    echo "  0) بازگشت"
    read -r -p "انتخاب: " action
  fi

  case "$action" in
    1)
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh"
      ;;
    2)
      local files=()
      mapfile -t files < <(ls -1t "$BACKUP_DIR"/sogand_beauty_db_*.sql.gz 2>/dev/null || true)
      if [[ ${#files[@]} -eq 0 ]]; then
        echo -e "${YELLOW}هیچ بکاپی یافت نشد.${NC}"
        return 0
      fi
      echo -e "${CYAN}بکاپ‌های موجود:${NC}"
      local idx=1
      for f in "${files[@]}"; do
        echo "  $idx) $(basename "$f") ($(du -h "$f" | awk '{print $1}'))"
        idx=$((idx + 1))
      done
      read -r -p "شماره فایل بکاپ برای بازیابی (0 برای لغو): " pick
      [[ -z "$pick" || "$pick" == "0" ]] && return 0
      local target="${files[$((pick - 1))]:-}"
      [[ ! -f "$target" ]] && { echo -e "${RED}انتخاب نامعتبر.${NC}"; return 1; }
      read -r -p "برای جایگزینی دیتابیس فعلی با $(basename "$target") عبارت RESTORE را تایپ کنید: " confirm
      [[ "$confirm" != "RESTORE" ]] && { echo "لغو شد."; return 0; }
      echo -e "${CYAN}▶ تهیه بکاپ ایمنی پیش از Restore...${NC}"
      SOGAND_INSTALL_DIR="$INSTALL_DIR" bash "$APP_DIR/deploy/backup-db.sh" || true
      echo -e "${CYAN}▶ بازیابی دیتابیس...${NC}"
      gunzip -c "$target" | docker exec -i sogand_beauty_postgres psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}"
      dc restart app
      echo -e "${GREEN}✔ بازیابی دیتابیس با موفقیت انجام شد.${NC}"
      ;;
    3)
      if [[ -f "$CRON_FILE" ]]; then
        echo -e "${GREEN}بکاپ شبانه فعال است:${NC}"
        cat "$CRON_FILE"
        read -r -p "آیا می‌خواهید غیرفعالش کنید؟ [y/N]: " ans
        [[ "$ans" =~ ^[Yy]$ ]] && rm -f "$CRON_FILE" && echo "غیرفعال شد."
      else
        echo -e "${YELLOW}بکاپ شبانه غیرفعال است.${NC}"
        read -r -p "آیا ساعت ۰۳:۰۰ بامداد فعال شود؟ [Y/n]: " ans
        if [[ ! "$ans" =~ ^[Nn]$ ]]; then
          cat > "$CRON_FILE" <<EOF
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
0 3 * * * root SOGAND_INSTALL_DIR=${INSTALL_DIR} ${APP_DIR}/deploy/backup-db.sh >> ${LOG_DIR}/backup.log 2>&1
EOF
          chmod 644 "$CRON_FILE"
          echo -e "${GREEN}✔ بکاپ شبانه فعال شد.${NC}"
        fi
      fi
      ;;
  esac
}

cmd_sms_config() {
  load_env
  echo -e "\n${CYAN}تنظیمات و تست پنل پیامک (فعال: ${SMS_PROVIDER:-console}):${NC}"
  echo "  1) Kavenegar (کاوه‌نگار - الگوی خدماتی)"
  echo "  2) SMS.ir (ایده‌پردازان)"
  echo "  3) Console (شبیه‌ساز توسعه بدون ارسال واقعی)"
  echo "  4) ارسال پیامک تست فوری با سرویس فعلی"
  echo "  0) بازگشت"
  read -r -p "انتخاب: " c
  case "$c" in
    1)
      read -r -p "KAVENEGAR_API_KEY: " key
      read -r -p "نام الگوی OTP [پیش‌فرض: ${SMS_TEMPLATE_OTP:-sogand-otp}]: " tpl_otp
      upsert_env "SMS_PROVIDER" "kavenegar"
      [[ -n "$key" ]] && upsert_env "KAVENEGAR_API_KEY" "$key"
      upsert_env "SMS_TEMPLATE_OTP" "${tpl_otp:-${SMS_TEMPLATE_OTP:-sogand-otp}}"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ پنل کاوه‌نگار ذخیره و اعمال شد.${NC}"
      ;;
    2)
      read -r -p "SMSIR_API_KEY: " key
      read -r -p "شناسه عددی قالب OTP (SMSIR_TEMPLATE_OTP): " tpl_otp
      upsert_env "SMS_PROVIDER" "smsir"
      [[ -n "$key" ]] && upsert_env "SMSIR_API_KEY" "$key"
      [[ -n "$tpl_otp" ]] && upsert_env "SMSIR_TEMPLATE_OTP" "$tpl_otp"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ پنل SMS.ir ذخیره و اعمال شد.${NC}"
      ;;
    3)
      upsert_env "SMS_PROVIDER" "console"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ حالت Console فعال شد.${NC}"
      ;;
    4)
      read -r -p "شماره موبایل تست (مثال 09123456789): " mob
      [[ -z "$mob" ]] && return 0
      dc exec -T app node -e "import('./dist/lib/sms/sms.service.js').then(async ({SmsService})=>{const r=await SmsService.sendTestSms(process.argv[1]); console.log(JSON.stringify(r.result));})" "$mob"
      ;;
    *) return 0 ;;
  esac
}

cmd_payment_config() {
  load_env
  echo -e "\n${CYAN}تنظیمات درگاه پرداخت بانکی (فعال: ${PAYMENT_PROVIDER:-mock}):${NC}"
  echo "  1) ZarinPal (زرین‌پال Live / Sandbox)"
  echo "  2) Zibal (زیبال)"
  echo "  3) Mock Shaparak Simulator (آزمایشی لوکال)"
  echo "  0) بازگشت"
  read -r -p "انتخاب: " c
  case "$c" in
    1)
      read -r -p "کد پذیرنده ۳۶ کاراکتری زرین‌پال (ZARINPAL_MERCHANT_ID): " mid
      read -r -p "حالت Sandbox فعال باشد؟ [y/N]: " sb
      upsert_env "PAYMENT_PROVIDER" "zarinpal"
      [[ -n "$mid" ]] && upsert_env "ZARINPAL_MERCHANT_ID" "$mid"
      [[ "$sb" =~ ^[Yy]$ ]] && upsert_env "ZARINPAL_SANDBOX" "true" || upsert_env "ZARINPAL_SANDBOX" "false"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ درگاه زرین‌پال ذخیره و فعال شد.${NC}"
      ;;
    2)
      read -r -p "مرچنت‌کد زیبال (یا 'zibal' برای تست): " zid
      upsert_env "PAYMENT_PROVIDER" "zibal"
      [[ -n "$zid" ]] && upsert_env "ZIBAL_MERCHANT" "$zid"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ درگاه زیبال ذخیره و فعال شد.${NC}"
      ;;
    3)
      upsert_env "PAYMENT_PROVIDER" "mock"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ شبیه‌ساز شاپرک فعال شد.${NC}"
      ;;
    *) return 0 ;;
  esac
}

cmd_security_menu() {
  load_env
  echo -e "\n${CYAN}امنیت، رمزهای عبور و لاگ ممیزی:${NC}"
  echo "  1) تغییر / بازنشانی رمز حساب پرسنلی (پیش‌فرض: director.sogand)"
  echo "  2) تغییر پین امنیتی تسویه گروهی پایا (PAYA_SETTLE_PIN)"
  echo "  3) مشاهده ۱۵ لاگ اخیر SecurityAuditLog"
  echo "  0) بازگشت"
  read -r -p "انتخاب: " c
  case "$c" in
    1)
      read -r -p "نام کاربری پرسنلی [Enter = director.sogand]: " uname
      uname="${uname:-director.sogand}"
      read -r -s -p "رمز جدید (حداقل ۸ کاراکتر): " npass; echo ""
      [[ ${#npass} -lt 8 ]] && { echo -e "${RED}رمز باید حداقل ۸ کاراکتر باشد.${NC}"; return 1; }
      dc exec -T app npx tsx scripts/reset-admin-password.ts "$uname" "$npass"
      ;;
    2)
      read -r -p "پین جدید تسویه پایا (مثال: ۶ رقمی): " npin
      [[ -z "$npin" ]] && return 0
      upsert_env "PAYA_SETTLE_PIN" "$npin"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ پین پایا به‌روزرسانی شد.${NC}"
      ;;
    3)
      docker exec sogand_beauty_postgres psql -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" -c \
        "SELECT \"createdAt\"::timestamp(0), \"actorName\", \"target\", left(\"action\", 65) AS action FROM \"SecurityAuditLog\" ORDER BY \"createdAt\" DESC LIMIT 15;"
      ;;
    *) return 0 ;;
  esac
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
        echo -e "${RED}✖ دامنه ${dom} در ${f} استفاده شده است.${NC}"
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
    echo -e "${RED}✖ خطا در nginx -t؛ فایل قبلی برگردانده شد.${NC}"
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
    echo -e "\n${CYAN}تنظیمات دامنه، پورت و گواهی SSL:${NC}"
    echo "  1) صدور گواهی جدید Let's Encrypt SSL (با بررسی پیش‌نیاز DNS)"
    echo "  2) تمدید / آزمایش تمدید خودکار SSL (certbot renew --dry-run)"
    echo "  3) تغییر دامنه و تنظیم ایزوله Nginx"
    echo "  4) تغییر پورت لوپ‌بک داخلی (فعلی: ${port})"
    echo "  0) بازگشت"
    read -r -p "انتخاب: " mode
  fi

  case "$mode" in
    1)
      local def_dom="${APP_BASE_URL#https://}"; def_dom="${def_dom#http://}"; def_dom="${def_dom%%/*}"; def_dom="${def_dom%%:*}"
      [[ "$def_dom" == "127.0.0.1" ]] && def_dom=""
      read -r -p "نام دامنه [${def_dom}]: " dom
      dom="${dom:-$def_dom}"
      dom="${dom#https://}"; dom="${dom#http://}"; dom="${dom%%/*}"
      [[ -z "$dom" ]] && { echo -e "${RED}دامنه نامعتبر است.${NC}"; return 1; }

      if ! command -v nginx >/dev/null 2>&1; then
        apt-get update -qq && apt-get install -y -qq nginx && systemctl enable --now nginx
      fi
      if [[ ! -f "$NGINX_AVAIL" ]] || ! grep -qE "\b${dom//./\\.}\b" "$NGINX_AVAIL"; then
        write_isolated_nginx "$dom" "$port" || return 1
      fi
      if ! command -v certbot >/dev/null 2>&1; then
        apt-get update -qq && apt-get install -y -qq certbot python3-certbot-nginx
      fi

      local srv_ip dom_ips
      srv_ip=$(curl -4fsSL --max-time 5 https://api.ipify.org 2>/dev/null || true)
      dom_ips=$(getent ahostsv4 "$dom" 2>/dev/null | awk '{print $1}' | sort -u | tr '\n' ' ' || true)
      if [[ -n "$srv_ip" ]] && ! echo "$dom_ips" | grep -qw "$srv_ip"; then
        echo -e "${YELLOW}⚠ رکورد DNS دامنه (${dom_ips:-نامشخص}) با IP سرور (${srv_ip}) منطبق نیست.${NC}"
        read -r -p "ادامه با وجود عدم تطابق DNS؟ [y/N]: " ans
        [[ "$ans" =~ ^[Yy]$ ]] || return 0
      fi

      read -r -p "ایمیل اعلان Let's Encrypt (Enter برای بدون ایمیل): " em
      local email_args=(--register-unsafely-without-email)
      [[ -n "$em" ]] && email_args=(--email "$em")
      certbot --nginx -d "$dom" --redirect --non-interactive --agree-tos "${email_args[@]}"
      systemctl enable --now certbot.timer >/dev/null 2>&1 || true
      upsert_env "APP_BASE_URL" "https://${dom}"
      upsert_env "ALLOWED_ORIGINS" "https://${dom}"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ گواهی SSL صادر و APP_BASE_URL به https://${dom} به‌روزرسانی شد.${NC}"
      ;;
    2)
      certbot renew --dry-run
      local dom="${APP_BASE_URL#https://}"; dom="${dom#http://}"; dom="${dom%%/*}"
      [[ -f "/etc/letsencrypt/live/${dom}/fullchain.pem" ]] && openssl x509 -dates -noout -in "/etc/letsencrypt/live/${dom}/fullchain.pem"
      ;;
    3)
      read -r -p "دامنه جدید (مثال: sogand-beauty.ir): " ndom
      ndom="${ndom#https://}"; ndom="${ndom#http://}"; ndom="${ndom%%/*}"
      [[ -z "$ndom" ]] && return 0
      write_isolated_nginx "$ndom" "$port" || return 1
      upsert_env "APP_BASE_URL" "http://${ndom}"
      upsert_env "ALLOWED_ORIGINS" "https://${ndom},http://${ndom}"
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ دامنه Nginx تنظیم شد؛ برای HTTPS گزینه ۱ (صدور SSL) را اجرا کنید.${NC}"
      ;;
    4)
      read -r -p "پورت لوپ‌بک جدید (4000-4999): " nport
      [[ ! "$nport" =~ ^[0-9]+$ ]] && { echo -e "${RED}پورت نامعتبر است.${NC}"; return 1; }
      is_port_free "$nport" || { echo -e "${RED}پورت ${nport} توسط سرویس دیگری اشغال است!${NC}"; return 1; }
      upsert_env "APP_HOST_PORT" "$nport"
      if [[ -f "$NGINX_AVAIL" ]]; then
        sed -i -E "s|proxy_pass http://127\.0\.0\.1:[0-9]+;|proxy_pass http://127.0.0.1:${nport};|g" "$NGINX_AVAIL"
        nginx -t && systemctl reload nginx
      fi
      dc up -d --force-recreate app
      echo -e "${GREEN}✔ پورت به 127.0.0.1:${nport} تغییر یافت.${NC}"
      ;;
    *) return 0 ;;
  esac
}

cmd_show_summary() {
  if [[ ! -f "$RESULT_FILE" ]]; then
    echo -e "${YELLOW}فایل خلاصه نصب یافت نشد.${NC}"
    return 0
  fi
  echo -e "\n${CYAN}خلاصه اطلاعات نصب (${RESULT_FILE}):${NC}"
  grep -v -E "^(ADMIN_PASSWORD|PAYA_SETTLE_PIN)=" "$RESULT_FILE"
  echo "ADMIN_PASSWORD=********"
  echo "PAYA_SETTLE_PIN=******"
  read -r -p "آیا رمز و پین ذخیره شده نمایش داده شود؟ [y/N]: " rev
  if [[ "$rev" =~ ^[Yy]$ ]]; then
    echo -e "${YELLOW}--- اطلاعات محرمانه ---${NC}"
    grep -E "^(ADMIN_PASSWORD|PAYA_SETTLE_PIN)=" "$RESULT_FILE"
  fi
}

cmd_uninstall() {
  echo -e "\n${RED}${BOLD}⚠ هشدار حذف کامل و ایزوله سامانه Sogand Beauty${NC}"
  echo "سایر پروژه‌ها، کانتینرها و سایت‌های Nginx سرور دست‌نخورده باقی خواهند ماند."
  read -r -p "برای تایید دقیقاً عبارت «DELETE SOGAND-BEAUTY» را تایپ کنید: " confirm
  [[ "$confirm" != "DELETE SOGAND-BEAUTY" ]] && { echo "حذف لغو شد."; return 0; }

  read -r -p "آیا والیوم دیتابیس (sogand_beauty_pg_data) و بکاپ‌ها هم حذف شوند؟ [y/N]: " del_data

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

  rm -f "$CRON_FILE" /usr/local/bin/sogand-beauty
  if [[ "$del_data" =~ ^[Yy]$ ]]; then
    rm -rf "$INSTALL_DIR"
  else
    rm -rf "$APP_DIR" "$INSTALL_DIR/config" "$INSTALL_DIR/bin" "$LOG_DIR"
    echo -e "${YELLOW}بکاپ‌ها و فایل‌های آپلود در ${INSTALL_DIR} حفظ شدند.${NC}"
  fi
  echo -e "${GREEN}✔ سامانه Sogand Beauty به صورت کامل و بدون هیچ اثری روی پروژه‌های دیگر حذف شد.${NC}"
  exit 0
}

show_cli_help() {
  cat <<'EOF'
Sogand Beauty CLI Manager (sogand-beauty)

Usage:
  sudo sogand-beauty              Launch interactive menu
  sudo sogand-beauty <command>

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
  --help        Show this help
EOF
}

interactive_loop() {
  while true; do
    print_status_header
    echo "  1) وضعیت کامل سرویس‌ها و مصرف منابع (Status & Health)"
    echo "  2) مدیریت سرویس‌ها (Start / Stop / Restart)"
    echo "  3) به‌روزرسانی سامانه (Safe Update & Migrate)"
    echo "  4) مشاهده لاگ‌های زنده (Live Logs)"
    echo "  5) بکاپ و بازیابی اطلاعات (Backup & Restore)"
    echo "  6) تنظیمات و تست پنل پیامک (SMS Panel Config & Test)"
    echo "  7) تنظیمات درگاه پرداخت (Payment Gateway Config)"
    echo "  8) امنیت، تغییر رمز مالک و پین پایا (Security & Passwords)"
    echo "  9) تنظیمات دامنه، پورت و گواهی SSL (Domain, Port, Nginx & SSL)"
    echo " 10) مشاهده خلاصه اطلاعات نصب (Show Install Summary)"
    echo -e " 11) ${RED}حذف کامل و ایزوله سامانه (Clean Surgical Uninstall)${NC}"
    echo "  0) خروج (Exit)"
    echo ""
    read -r -p "شماره عملیات [0-11]: " choice || break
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
      *)  echo -e "${RED}گزینه نامعتبر.${NC}"; sleep 1 ;;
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
    *)           echo -e "${RED}دستور نامعتبر: ${sub}${NC}"; show_cli_help; exit 1 ;;
  esac
}

main "$@"
