#!/usr/bin/env python3
"""
CLI_Tool.py - Lightweight DevOps System & Log Diagnostic Tool.

This utility provides basic administrative health checks for Linux systems:
1. Disk usage calculation on the root filesystem (/).
2. Linux systemd service status verification via systemctl.
3. Stream-based log scanning for quick incident triage.
"""

import argparse
import logging
import os
import shutil
import subprocess
import sys

# ----------------------------------------------------------------------
# 1. LOGGING SETUP
# Configure root logging with standard timestamps and log level labels.
# Emitting to standard output ensures logs can be piped into CI/CD sinks.
# ----------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)

# ----------------------------------------------------------------------
# 2. ARGUMENT PARSER (CLI Interface)
# Expose user-facing flags with automatic type validation and help text.
# ----------------------------------------------------------------------
parser = argparse.ArgumentParser(
    prog="devops_tool.py",
    description="Automated DevOps helper for disk, service, and log inspections."
)

# Flag 1: Boolean switch to calculate storage space
parser.add_argument(
    "--check-disk",
    action="store_true",
    help="Calculate root (/) disk usage percentage and alert if above 85%%"
)

# Flag 2: String argument expecting a Linux systemd service name
parser.add_argument(
    "--check-service",
    type=str,
    metavar="SERVICE_NAME",
    help="Check if a systemd service is active (e.g., ssh, nginx, docker)"
)

# Flag 3: String argument pointing to an existing log file
parser.add_argument(
    "--scan-log",
    type=str,
    metavar="FILE_PATH",
    help="Path to an application or system log file to search for ERROR entries"
)

# Parse inputs provided on the command line
args = parser.parse_args()

# ----------------------------------------------------------------------
# 3. TASK LOGIC & EXECUTION
# ----------------------------------------------------------------------

# -------------------------
# Task A: Disk Health Check
# -------------------------
if args.check_disk:
    logging.info("Checking disk space on root filesystem (/)...")

    # shutil.disk_usage returns a named tuple: (total, used, free) in bytes
    total, used, free = shutil.disk_usage("/")
    used_percent = (used / total) * 100

    logging.info(f"Disk Usage: {used_percent:.1f}%")

    # Operational threshold: Warn the administrator if storage capacity exceeds 85%
    if used_percent > 85.0:
        logging.warning("ALERT: Disk usage is above 85% threshold!")
    else:
        logging.info("Disk space is healthy and within normal operating parameters.")

# ------------------------------------
# Task B: Systemd Service Verification
# ------------------------------------
if args.check_service:
    logging.info(f"Checking status for service: {args.check_service}...")

    # Passing the command as a list ['systemctl', 'is-active', ...] avoids shell injection
    command = ["systemctl", "is-active", args.check_service]

    try:
        # capture_output=True captures stdout/stderr into Python memory
        # text=True decodes raw bytes into a Python UTF-8 string automatically
        result = subprocess.run(command, capture_output=True, text=True)
        status = result.stdout.strip()

        # 'systemctl is-active' outputs 'active' on success
        if status == "active":
            logging.info(f"Service '{args.check_service}' is RUNNING.")
        else:
            logging.error(f"ALERT: Service '{args.check_service}' is NOT running (Status: {status})")

    except FileNotFoundError:
        # Triggered on non-Linux or bare-metal environments lacking systemd
        logging.warning("'systemctl' binary not found. This check is only supported on Linux/systemd.")

# -----------------------------------------
# Task C: Log File Scanning & Error Parsing
# -----------------------------------------
if args.scan_log:
    logging.info(f"Scanning log file '{args.scan_log}' for errors...")

    # Pre-validate file presence before attempting file read operations
    if not os.path.exists(args.scan_log):
        logging.error(f"File not found: {args.scan_log}")
        sys.exit(1)

    error_count = 0

    # Stream the file line-by-line to prevent high memory consumption on large files
    with open(args.scan_log, "r", encoding="utf-8", errors="replace") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1
                print(f"  -> Found: {line.strip()}")

    logging.info(f"Scan complete. Total ERROR entries found: {error_count}")

# -------------------------------------------------------------
# Fallback: Print help message if the user ran the script bare
# -------------------------------------------------------------
if not (args.check_disk or args.check_service or args.scan_log):
    parser.print_help()
