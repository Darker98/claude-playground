#!/usr/bin/env bash
# Optional clock for play sessions that have a rough time budget.
# It reports time; it isn't a deadline. Sessions have no limit by default.
#   bash tools/session.sh start 10   # start a 10-minute session
#   bash tools/session.sh left       # how much time is left
#   bash tools/session.sh end        # finish and report time used
set -euo pipefail
cd "$(dirname "$0")/.."
STATE=.session

fmt_clock() { date -d "@$1" +%H:%M:%S 2>/dev/null || date -r "$1" +%H:%M:%S; }
fmt_dur() { local s=$1; printf '%dm %02ds' $((s / 60)) $((s % 60)); }

case "${1:-}" in
  start)
    mins="${2:?usage: session.sh start <minutes>}"
    now=$(date +%s)
    end=$((now + mins * 60))
    echo "$now $end $mins" > "$STATE"
    echo "Clock started: about $mins min, until around $(fmt_clock "$end")."
    ;;
  left)
    [[ -f $STATE ]] || { echo "No session running."; exit 1; }
    read -r start end mins < "$STATE"
    rem=$((end - $(date +%s)))
    if (( rem <= 0 )); then
      echo "The $mins min have passed ($(fmt_dur $((-rem))) ago). Find a calm stopping point and note it in NOW.md."
    else
      echo "About $(fmt_dur "$rem") left of $mins min."
    fi
    ;;
  end)
    [[ -f $STATE ]] || { echo "No session running."; exit 1; }
    read -r start end mins < "$STATE"
    used=$(($(date +%s) - start))
    rm -f "$STATE"
    echo "Clock stopped. Used $(fmt_dur "$used") of $mins min."
    ;;
  *)
    echo "usage: session.sh start <minutes> | left | end"
    exit 1
    ;;
esac
