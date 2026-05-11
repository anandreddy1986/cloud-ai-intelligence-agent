#!/bin/bash
# Push Cloud AI Intelligence Agent to GitHub
# Repository: https://github.com/anandreddy1986/cloud-ai-intelligence-agent

echo "========================================================================"
echo "PUSHING TO GITHUB"
echo "========================================================================"
echo ""
echo "GitHub Profile: https://github.com/anandreddy1986"
echo "Repository: cloud-ai-intelligence-agent"
echo ""

# Check if already has remote
if git remote get-url origin 2>/dev/null; then
    echo "✓ Remote 'origin' already configured"
    git remote -v
else
    echo "Adding GitHub remote..."
    git remote add origin https://github.com/anandreddy1986/cloud-ai-intelligence-agent.git
    echo "✓ Remote added"
fi

echo ""
echo "Current branch: $(git branch --show-current)"
echo "Commits ready to push:"
git log --oneline

echo ""
echo "========================================================================"
echo "READY TO PUSH"
echo "========================================================================"
echo ""
echo "To push to GitHub, run:"
echo ""
echo "  git push -u origin main"
echo ""
echo "Or run this script with --push flag:"
echo ""
echo "  ./PUSH_TO_GITHUB.sh --push"
echo ""

if [ "$1" == "--push" ]; then
    echo "Pushing to GitHub..."
    git push -u origin main
    echo ""
    echo "✓ Pushed to https://github.com/anandreddy1986/cloud-ai-intelligence-agent"
fi
