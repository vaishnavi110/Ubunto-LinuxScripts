#!/bin/bash

# 1. VARIABLES
TARGET_DIR="$HOME"
THRESHOLD=80

# 2. FUNCTION
generate_report() {
    echo "=============================="
    echo "     SIMPLE DISK REPORT       "
    echo "=============================="
    echo "Scanning: $TARGET_DIR"
    echo ""

    # Get current disk percentage of root partition
    CURRENT_USAGE=$(df / | awk 'NR==2 {print $5}' | tr -d '%')
    echo "Root Disk Usage: ${CURRENT_USAGE}%"

    # 3. IF-ELSE CONDITION
    if [ "$CURRENT_USAGE" -gt "$THRESHOLD" ]; then
        echo "Status: Warning - Disk is almost full!"
    else
        echo "Status: Healthy (under ${THRESHOLD}%)"
    fi
    echo ""

    # 4. FOR LOOP (Iterate through items in the directory)
    echo "Sizes of items in your folder:"
    for item in "$TARGET_DIR"/*; do
        du -sh "$item" 2>/dev/null
    done

    echo "=============================="
    echo "Report finished."
}

# Run the function
generate_report