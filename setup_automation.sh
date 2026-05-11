#!/bin/bash
# Setup Friday Automation for Cloud AI Weekly Reports

echo "======================================================================="
echo "SETTING UP FRIDAY AUTOMATION"
echo "======================================================================="

# Create logs directory
echo ""
echo "Creating logs directory..."
mkdir -p /Users/anareddy/Desktop/Cloud_AI_Product_Manager/logs
echo "✓ Logs directory created"

# Copy plist to LaunchAgents
echo ""
echo "Installing launchd job..."
cp /Users/anareddy/Desktop/Cloud_AI_Product_Manager/com.cloudai.weekly.plist \
   ~/Library/LaunchAgents/com.cloudai.weekly.plist

echo "✓ Copied plist to ~/Library/LaunchAgents/"

# Load the job
echo ""
echo "Loading launchd job..."
launchctl unload ~/Library/LaunchAgents/com.cloudai.weekly.plist 2>/dev/null || true
launchctl load ~/Library/LaunchAgents/com.cloudai.weekly.plist

# Verify it's loaded
echo ""
echo "Verifying job is loaded..."
if launchctl list | grep -q com.cloudai.weekly; then
    echo "✓ Job loaded successfully"
else
    echo "✗ Job failed to load"
    exit 1
fi

echo ""
echo "======================================================================="
echo "AUTOMATION SETUP COMPLETE"
echo "======================================================================="
echo ""
echo "Schedule: Every Friday at 2:00 PM"
echo "Script: /Users/anareddy/Desktop/Cloud_AI_Product_Manager/weekly_report.py"
echo "Logs: /Users/anareddy/Desktop/Cloud_AI_Product_Manager/logs/weekly_report.log"
echo ""
echo "To test manually:"
echo "  python3 /Users/anareddy/Desktop/Cloud_AI_Product_Manager/weekly_report.py"
echo ""
echo "To trigger now (without waiting for Friday):"
echo "  launchctl start com.cloudai.weekly"
echo ""
echo "To check status:"
echo "  launchctl list | grep cloudai"
echo ""
echo "To view logs:"
echo "  tail -f /Users/anareddy/Desktop/Cloud_AI_Product_Manager/logs/weekly_report.log"
echo ""
echo "To uninstall:"
echo "  launchctl unload ~/Library/LaunchAgents/com.cloudai.weekly.plist"
echo "  rm ~/Library/LaunchAgents/com.cloudai.weekly.plist"
echo ""
