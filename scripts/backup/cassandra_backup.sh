DATA_DIR="/var/lib/cassandra/data"
WORK_DIR="/var/backups/cassandra"
export PATH="/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin"   # cron has a minimal PATH

NODE="$(hostname)"
NODE_IP="$(hostname -I | awk '{print $1}')"
TAG="backup_$(date -u +%Y%m%dT%H%M%SZ)"
STAGE="$WORK_DIR/$TAG"
ARCHIVE="$WORK_DIR/${NODE}_${TAG}.tar.gz"

log() { echo "[$(date -u +%FT%TZ)] [$NODE] $*"; }
trap 'log "BACKUP FAILED (line $LINENO)"' ERR

log "Starting backup $TAG of keyspace $KEYSPACE"
mkdir -p "$STAGE"

# 1. Snapshot (hard links to the current data files; fast and uses little space)
nodetool snapshot -t "$TAG" -- "$KEYSPACE"
log "Snapshot $TAG created"

# 2. Schema export (credentials come from /root/.cassandra/cqlshrc, not this script)
cqlsh "$NODE_IP" -e "DESCRIBE KEYSPACE $KEYSPACE" > "$STAGE/schema.cql"
log "Schema exported ($(wc -l < "$STAGE/schema.cql") lines)"

# 3. Archive: schema + every table's snapshot folder, with paths relative to DATA_DIR
mapfile -t SNAP_DIRS < <(cd "$DATA_DIR" && find "$KEYSPACE" -type d -path "*/snapshots/$TAG")
if [ "${#SNAP_DIRS[@]}" -eq 0 ]; then
  log "No snapshot folders found for $TAG"
  exit 1
fi
tar -czf "$ARCHIVE" -C "$STAGE" schema.cql -C "$DATA_DIR" "${SNAP_DIRS[@]}"
log "Archive created: $(du -h "$ARCHIVE" | cut -f1)"

# 4. Upload with the VM's managed identity (no keys or passwords stored)
az login --identity --output none
az storage blob upload \
  --account-name "$STORAGE_ACCOUNT" \
  --container-name "$CONTAINER" \
  --name "$NODE/$(basename "$ARCHIVE")" \
  --file "$ARCHIVE" \
  --auth-mode login \
  --only-show-errors --output none
log "Uploaded to $CONTAINER/$NODE/$(basename "$ARCHIVE")"

# 5. Clean up local copies (the uploaded archive is the backup)
nodetool clearsnapshot -t "$TAG" -- "$KEYSPACE"
rm -rf "$STAGE" "$ARCHIVE"
