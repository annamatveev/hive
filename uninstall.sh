#!/bin/bash
# Stops Hive and removes it from login (macOS or Linux). Your TASKS.md files and ~/.hive are untouched.
case "$(uname -s)" in
  Darwin)
    LABEL="com.$(whoami).hive"
    launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
    rm -f "$HOME/Library/LaunchAgents/$LABEL.plist" ;;
  Linux)
    systemctl --user disable --now hive.service 2>/dev/null || true
    rm -f "$HOME/.config/systemd/user/hive.service"
    pkill -f "hive/server.py" 2>/dev/null || true ;;
esac
echo "Stopped."
