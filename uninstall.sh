#!/bin/bash
# Stops the tasks overview and removes it from login.
LABEL="com.$(whoami).tasks-overview"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
rm -f "$HOME/Library/LaunchAgents/$LABEL.plist"
echo "Stopped. The files in this folder are untouched."
