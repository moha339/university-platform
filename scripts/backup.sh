#!/bin/bash
# Database backup script
# Run daily via cron: 0 2 * * * /path/to/backup.sh

BACKUP_DIR="/backups/university-platform"
DB_NAME="university_admissions"
DB_USER="postgres"
DB_HOST="localhost"
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
BACKUP_FILE="$BACKUP_DIR/db_backup_$TIMESTAMP.sql.gz"

# Create backup directory if it doesn't exist
mkdir -p $BACKUP_DIR

# Backup database
pg_dump -h $DB_HOST -U $DB_USER -d $DB_NAME | gzip > $BACKUP_FILE

# Backup uploads directory
tar -czf "$BACKUP_DIR/uploads_backup_$TIMESTAMP.tar.gz" /path/to/uploads

# Remove backups older than 30 days
find $BACKUP_DIR -name "*.sql.gz" -mtime +30 -delete
find $BACKUP_DIR -name "*.tar.gz" -mtime +30 -delete

echo "Backup completed: $BACKUP_FILE"
