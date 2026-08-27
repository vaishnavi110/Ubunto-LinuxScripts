# DevOps Helper Tool

A lightweight Python command-line utility designed for basic system diagnostics, systemd daemon verification, and log parsing.

---

## Features

- **Disk Monitoring (`--check-disk`):** Computes root (`/`) partition utilization and raises a warning if capacity exceeds 85%.
- **Service Status (`--check-service`):** Executes `systemctl is-active` via Python `subprocess` to check if key daemons (e.g., SSH, Nginx, Docker) are running.
- **Log Error Parser (`--scan-log`):** Reads application or system log files line-by-line to locate and count `ERROR` events without high memory usage.

---

## Prerequisites

- **Python:** Python 3.8+
- **Operating System:** Linux (Ubuntu / Debian / WSL2)

---

## CLI Usage & Examples

### 1. View Help Menu
Display all available command-line flags and descriptions:
```bash
python3 devops_tool.py --help
