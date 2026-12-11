#!/usr/bin/env bash
set -euo pipefail

# Sogand Beauty - Isolated PostgreSQL & Uploads Backup Script (14-day retention)

INSTALL_DIR="${SOGAND_INSTALL_DIR:-/opt/sogand-beauty}"
if [ -f "$INSTALL_DIR/config/.env.production" ]; then
  ENV_FILE="$INSTALL_DIR/config/.env.production"
  BACKUP_DIR="${SOGAND_BACKUP_DIR:-$INSTALL_DIR/backups}"
  UPLOADS_DIR="${SOGAND_UPLOADS_DIR:-$INSTALL_DIR/data/uploads}"
else
  ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
  ENV_FILE="$ROOT_DIR/.env.production"
  BACKUP_DIR="${SOGAND_BACKUP_DIR:-$ROOT_DIR/backups}"
  UPLOADS_DIR="${SOGAND_UPLOADS_DIR:-$ROOT_DIR/data/uploads}"
fi

TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
RETENTION_DAYS="${SOGAND_RETENTION_DAYS:-14}"

if [ ! -f "$ENV_FILE" ]; then
  echo "[ERR] Env file not found: $ENV_FILE" >&2
  exit 1
fi

set -a
# shellcheck disable=SC1090
source "$ENV_FILE"
set +a

mkdir -p "$BACKUP_DIR"

PG_OUT="$BACKUP_DIR/sogand_beauty_db_${TIMESTAMP}.sql.gz"
UPLOADS_OUT="$BACKUP_DIR/sogand_beauty_uploads_${TIMESTAMP}.tar.gz"

echo "[INFO] Dumping PostgreSQL database (${POSTGRES_DB}) from sogand_beauty_postgres..."
docker exec sogand_beauty_postgres pg_dump -U "${POSTGRES_USER}" -d "${POSTGRES_DB}" --clean --if-exists | gzip > "$PG_OUT"

if [ -d "$UPLOADS_DIR" ]; then
  echo "[INFO] Archiving uploaded files (${UPLOADS_DIR})..."
  tar -czf "$UPLOADS_OUT" -C "$(dirname "$UPLOADS_DIR")" "$(basename "$UPLOADS_DIR")"
fi

echo "[INFO] Pruning backups older than ${RETENTION_DAYS} days..."
find "$BACKUP_DIR" -type f -name "sogand_beauty_*.gz" -mtime +"$RETENTION_DAYS" -delete

echo "[OK] Backup completed:"
ls -lh "$PG_OUT" "$UPLOADS_OUT" 2>/dev/null || ls -lh "$PG_OUT"
