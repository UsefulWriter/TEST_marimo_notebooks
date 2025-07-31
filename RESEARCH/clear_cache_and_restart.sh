#!/bin/bash

echo "🧹 Clearing Marimo Cache and Restarting..."

# Kill any existing marimo processes
echo "1. Stopping existing Marimo processes..."
pkill -f "marimo run" 2>/dev/null || true
sleep 2

# Clear local project cache
echo "2. Clearing local project cache..."
rm -rf /Users/donaldhamilton/PycharmProjects/TEST_Notebook/__marimo__/cache/* 2>/dev/null || true

# Clear global marimo cache if it exists
echo "3. Clearing global Marimo cache..."
rm -rf ~/.marimo/cache/* 2>/dev/null || true

# Clear Python cache files
echo "4. Clearing Python cache files..."
find /Users/donaldhamilton/PycharmProjects/TEST_Notebook -name "*.pyc" -delete 2>/dev/null || true
find /Users/donaldhamilton/PycharmProjects/TEST_Notebook -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null || true

echo "5. Verifying no marimo processes are running..."
if pgrep -f "marimo run" > /dev/null; then
    echo "⚠️  Warning: Marimo processes still running. Force killing..."
    pkill -9 -f "marimo run" 2>/dev/null || true
    sleep 3
fi

echo "✅ Cache cleared and processes stopped!"
echo ""
echo "🚀 Now run: marimo run claude_course_marimo_fixed.py"
echo "   (with a fresh port if needed: marimo run claude_course_marimo_fixed.py --port 8888)"