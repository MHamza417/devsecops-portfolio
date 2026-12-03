#!/usr/bin/env bash
set -euo pipefail
LOG="$HOME/healthcheck.log"

check_disk() { df -h / | awk 'NR==2{print "Disk used: "$5}'; }
check_mem()  { free -m | awk '/Mem:/{printf "Memory used: %d/%d MB\n",$3,$2}'; }
check_cpu()  { echo "Load avg: $(cut -d' ' -f1-3 /proc/loadavg)"; }
check_services() {
  for s in ssh nginx; do
    if systemctl is-active --quiet "$s"; then echo "$s: running"
    else echo "$s: NOT running"; fi
  done
}

{
  echo "=== $(date '+%F %T') ==="
  check_disk; check_mem; check_cpu; check_services
} | tee -a "$LOG"
