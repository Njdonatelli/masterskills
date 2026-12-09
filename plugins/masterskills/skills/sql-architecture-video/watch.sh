#!/usr/bin/env bash
# usage: watch.sh <log> <deadline_s> <stall_s> -- <command...>
# Runs the command, writes <log>.exit with its exit code, and ends on
# done / failed / stalled / deadline. Reads the marker, never "process exists".
log="$1"; deadline="$2"; stall="$3"; shift 4
marker="$log.exit"; rm -f "$marker"; : > "$log"
( "$@" >>"$log" 2>&1; echo $? > "$marker" ) &
job=$!
start=$(date +%s)
while :; do
  now=$(date +%s)
  if [ -s "$marker" ]; then
    code=$(cat "$marker")
    [ "$code" = "0" ] && echo "WATCH: done (exit 0) after $((now-start))s" || echo "WATCH: failed (exit $code) after $((now-start))s"
    tail -5 "$log"; exit 0
  fi
  if [ $((now-start)) -ge "$deadline" ]; then
    kill -- -$job 2>/dev/null; kill $job 2>/dev/null; pkill -P $job 2>/dev/null
    echo "WATCH: timed out after ${deadline}s"; tail -5 "$log"; exit 0
  fi
  last=$(stat -c %Y "$log" 2>/dev/null || echo $start)
  if [ $((now-last)) -ge "$stall" ] && [ $((now-start)) -ge "$stall" ]; then
    kill $job 2>/dev/null; pkill -P $job 2>/dev/null
    echo "WATCH: stalled (no output for ${stall}s)"; tail -5 "$log"; exit 0
  fi
  sleep 5
done
