#!/bin/bash
# Export script for slack-resources-claude project
# Creates a compressed archive excluding unnecessary files

set -e

PROJECT_NAME="slack-resources-claude"
ARCHIVE_NAME="${PROJECT_NAME}-export-$(date +%Y%m%d-%H%M%S)"

echo "📦 Exporting ${PROJECT_NAME} project..."
echo "   Creating archive: ${ARCHIVE_NAME}.tar.gz"

# Create archive excluding unnecessary files
tar -czf "${ARCHIVE_NAME}.tar.gz" \
  --exclude='node_modules' \
  --exclude='__pycache__' \
  --exclude='*.pyc' \
  --exclude='*.pyo' \
  --exclude='.venv' \
  --exclude='venv' \
  --exclude='ENV' \
  --exclude='.slack' \
  --exclude='*.log' \
  --exclude='.env' \
  --exclude='.DS_Store' \
  --exclude='uv.lock' \
  --exclude='.git' \
  --exclude='apps/apps' \
  --exclude='.vscode' \
  --exclude='.idea' \
  .

echo "✅ Export complete!"
echo "📁 Archive created: ${ARCHIVE_NAME}.tar.gz"
echo ""
echo "📋 Next steps:"
echo "   1. Transfer ${ARCHIVE_NAME}.tar.gz to your new computer"
echo "   2. Extract: tar -xzf ${ARCHIVE_NAME}.tar.gz"
echo "   3. Follow the EXPORT_GUIDE.md for setup instructions"
echo ""
echo "💡 File size: $(du -h ${ARCHIVE_NAME}.tar.gz | cut -f1)"
