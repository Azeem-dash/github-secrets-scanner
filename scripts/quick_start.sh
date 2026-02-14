#!/bin/bash

echo "🚀 GitHub Secrets Scanner - Quick Start"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo "✅ pip3 found: $(pip3 --version)"
echo ""

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully!"
else
    echo "❌ Failed to install dependencies. Please check the error above."
    exit 1
fi

echo ""
echo "🎯 Ready to scan! Here are some example commands:"
echo ""
echo "1. Basic scan (REQUIRES TOKEN):"
echo "   python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN"
echo ""
echo "2. Scan with custom terms (REQUIRES TOKEN):"
echo "   python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --search-terms 'sk-proj' '.env' 'password'"
echo ""
echo "3. Scan with custom output (REQUIRES TOKEN):"
echo "   python3 github_secrets_scanner.py --token YOUR_GITHUB_TOKEN --output my_report.md --json results.json"
echo ""
echo "4. Run example script (REQUIRES TOKEN):"
echo "   python3 demo_with_token.py"
echo ""
echo "5. Get help:"
echo "   python3 github_secrets_scanner.py --help"
echo ""
echo "📚 For more information, see README.md"
echo ""
echo "🔑 IMPORTANT: GitHub token is REQUIRED for all searches!"
echo "   Get a token at: https://github.com/settings/tokens"
echo ""
echo "🔍 Happy scanning!"
