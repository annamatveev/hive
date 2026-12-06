#!/bin/bash
# Starts Hive at http://localhost:8765 now and at every login (macOS or Linux).
# Undo: bash uninstall.sh. On Windows use install.ps1 instead.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
PY="$(command -v python3 || command -v python || true)"
[ -n "$PY" ] || { echo "Python 3 not found. Install it from python.org, then run this again."; exit 1; }
mkdir -p "$HOME/.hive"
LOG="$HOME/.hive/server.log"
URL="http://localhost:8765"

case "$(uname -s)" in
  Darwin)
    LABEL="com.$(whoami).hive"
    PLIST="$HOME/Library/LaunchAgents/$LABEL.plist"
    mkdir -p "$HOME/Library/LaunchAgents"
    cat > "$PLIST" <<PLIST
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$LABEL</string>
  <key>ProgramArguments</key><array><string>$PY</string><string>$DIR/server.py</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>$LOG</string>
  <key>StandardErrorPath</key><string>$LOG</string>
</dict></plist>
PLIST
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
    launchctl bootstrap "gui/$(id -u)" "$PLIST"
    OPEN="open"
    ;;
  Linux)
    if command -v systemctl >/dev/null && systemctl --user show-environment >/dev/null 2>&1; then
      UNIT="$HOME/.config/systemd/user/hive.service"
      mkdir -p "$(dirname "$UNIT")"
      cat > "$UNIT" <<UNIT
[Unit]
Description=Hive task board (http://localhost:8765)

[Service]
ExecStart=$PY $DIR/server.py
Restart=always
StandardOutput=append:$LOG
StandardError=append:$LOG

[Install]
WantedBy=default.target
UNIT
      systemctl --user daemon-reload
      systemctl --user enable --now hive.service
      systemctl --user restart hive.service
    else  # no systemd user session: just start it now
      nohup "$PY" "$DIR/server.py" >>"$LOG" 2>&1 &
      echo "No systemd user session found, so Hive won't start at login. Run /hive (or this script) to start it."
    fi
    OPEN="xdg-open"
    ;;
  *)
    echo "On Windows, run: powershell -ExecutionPolicy Bypass -File install.ps1"; exit 1 ;;
esac

sleep 1
command -v "$OPEN" >/dev/null && "$OPEN" "$URL" >/dev/null 2>&1 || true
echo "Hive is running at $URL (starts at login). Log: $LOG"
