#!/usr/bin/env bash
set -euo pipefail

# Sogand Beauty - Standalone Isolated Compose Deploy Helper

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTALL_DIR="${SOGAND_INSTALL_DIR:-/opt/sogand-beauty}"

if [ -f "$INSTALL_DIR/config/.env.production" ]; then
  ENV_FILE="$INSTALL_DIR/config/.env.production"
  COMPOSE_FILE="$INSTALL_DIR/app/docker-compose.prod.yml"
  UPLOADS_DIR="$INSTALL_DIR/data/uploads"
else
  ENV_FILE="$ROOT_DIR/.env.production"
  COMPOSE_FILE="$ROOT_DIR/docker-compose.prod.yml"
  UPLOADS_DIR="$ROOT_DIR/data/uploads"
fi

echo "----------------------------------------------------------------"
echo "  Sogand Beauty (Gloss Dream) - Isolated Stack Deploy"
echo "----------------------------------------------------------------"

if [ ! -f "$ENV_FILE" ]; then
  echo "[ERR] Env file not found: $ENV_FILE" >&2
  echo "      Run 'sudo bash install.sh' (recommended) or configure $ENV_FILE first." >&2
  exit 1
fi

set -a
# shellcheck disable=SC1090
source "$ENV_FILE"
set +a

HOST_PORT="${APP_HOST_PORT:-4000}"

if [ -z "${JWT_SECRET:-}" ] || [ "${#JWT_SECRET}" -lt 32 ] || echo "$JWT_SECRET" | grep -qiE "REPLACE_WITH|change_in_production|change_me|secret|2026"; then
  echo "[ERR] JWT_SECRET in $ENV_FILE is missing, too short (<32 chars), or uses a placeholder." >&2
  exit 1
fi

if [ -z "${POSTGRES_PASSWORD:-}" ] || [ "${#POSTGRES_PASSWORD}" -lt 12 ] || echo "$POSTGRES_PASSWORD" | grep -qiE "REPLACE_WITH|sogand_secure_pass|password"; then
  echo "[ERR] POSTGRES_PASSWORD in $ENV_FILE is weak or uses a placeholder." >&2
  exit 1
fi

mkdir -p "$UPLOADS_DIR"
chown -R 1000:1000 "$UPLOADS_DIR" 2>/dev/null || true
chmod 775 "$UPLOADS_DIR" || true

echo "[1/3] Building and starting isolated stack (project: sogand-beauty)..."
docker compose -p sogand-beauty --env-file "$ENV_FILE" -f "$COMPOSE_FILE" up -d --build

echo "[2/3] Waiting for http://127.0.0.1:${HOST_PORT}/api/v1/health..."
ATTEMPTS=0
MAX_ATTEMPTS=30
until curl -fsS "http://127.0.0.1:${HOST_PORT}/api/v1/health" >/dev/null 2>&1; do
  ATTEMPTS=$((ATTEMPTS + 1))
  if [ "$ATTEMPTS" -ge "$MAX_ATTEMPTS" ]; then
    echo "[ERR] Health check timed out after $MAX_ATTEMPTS attempts." >&2
    docker compose -p sogand-beauty --env-file "$ENV_FILE" -f "$COMPOSE_FILE" logs --tail=60 app
    exit 1
  fi
  sleep 2
done

echo "[3/3] Stack status:"
docker compose -p sogand-beauty --env-file "$ENV_FILE" -f "$COMPOSE_FILE" ps
echo "[OK] Sogand Beauty listening on 127.0.0.1:${HOST_PORT}."
