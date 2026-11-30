#!/usr/bin/env bash
# Snapshot everything personal (content/, data/, media/, backend/.env) into $BACKUP_DIR.
# Holds the app's write lock (data/.lock, see apps/core/csvstore.data_lock) while archiving,
# so the CSVs and Markdown are consistent. Keeps the newest $KEEP archives.
# Run by study-backup.timer every night; run it by hand before risky changes.
set -euo pipefail

APP_DIR=${APP_DIR:-/srv/study-app}
BACKUP_DIR=${BACKUP_DIR:-/srv/backups}
KEEP=${KEEP:-14}

umask 077
mkdir -p "$BACKUP_DIR"
out="$BACKUP_DIR/study-app-$(date +%Y-%m-%d_%H%M%S).tar.gz"

cd "$APP_DIR"
flock data/.lock tar czf "$out.part" content data media backend/.env
mv "$out.part" "$out"

ls -1t "$BACKUP_DIR"/study-app-*.tar.gz | tail -n +$((KEEP + 1)) | xargs -r rm --
echo "$out"
