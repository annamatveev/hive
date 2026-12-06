#!/bin/bash
# Stops Hive and removes it from login (macOS or Linux). Your TASKS.md files and ~/.hive are untouched.
DIR="$(cd "$(dirname "$0")" && pwd)"
case "$(uname -s)" in
  Darwin)
    LABEL="com.$(whoami).hive"
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
    rm -f "$HOME/Library/LaunchAgents/$LABEL.plist" ;;
  Linux)
    systemctl --user disable --now hive.service 2>/dev/null || true
    rm -f "$HOME/.config/systemd/user/hive.service"
    # the no-systemd fallback: stop only this copy's server, owned by you
    DIR_RE=$(printf '%s' "$DIR" | sed 's/[][\\.^$*+?(){}|]/\\&/g')  # the path, escaped for the pattern
    pkill -u "$(id -u)" -f "python[0-9.]* $DIR_RE/server\.py$" 2>/dev/null || true ;;
esac
echo "Stopped."
