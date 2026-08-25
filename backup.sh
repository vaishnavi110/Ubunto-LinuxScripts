#!/bin/bash


# choosing where to backup and what to backup 
SOURCE="/home/vaishnavi/projects/linux-lab"
DESTINATION="/home/vaishnavi/projects"

# Getting current date and time

NOW=$(date +"%Y-%m-%d__%H-%M")

# creating backup File

tar -czf "$DESTINATION/backup_$NOW.tar.gz" "$SOURCE"

echo "Backup complete! File saved as backup_$NOW.tar.gz"

