#!/bin/bash

# Stock Metrics App - Deployment Script
echo "🚀 Stock Metrics App Deployment Script"
echo "======================================"

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    git branch -M main
fi

# Add all files
echo "📝 Adding files to Git..."
git add .

# Commit changes
echo "💾 Committing changes..."
git commit -m "Deploy Stock Metrics App - $(date)"

# Check if remote exists
if ! git remote get-url origin > /dev/null 2>&1; then
    echo "⚠️  No remote repository found."
    echo "Please add your GitHub repository:"
    echo "git remote add origin https://github.com/yourusername/stock-metrics-app.git"
    echo ""
    echo "Then run this script again."
    exit 1
fi

# Push to GitHub
echo "⬆️  Pushing to GitHub..."
git push origin main

echo ""
echo "✅ Deployment files ready!"
echo ""
echo "🌐 Next steps:"
echo "1. Go to https://share.streamlit.io"
echo "2. Sign in with GitHub"
echo "3. Click 'New app'"
echo "4. Select your repository"
echo "5. Set main file path: app.py"
echo "6. Click 'Deploy'"
echo ""
echo "🎉 Your app will be live in minutes!"

