#!/bin/bash
# Stops Hive and removes it from login.
LABEL="com.$(whoami).hive"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
rm -f "$HOME/Library/LaunchAgents/$LABEL.plist"
echo "Stopped. The files in this folder are untouched."
