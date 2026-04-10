#!/bin/bash
# Deployment script for production
# Usage: ./deploy.sh

set -e

REPO_PATH="/var/www/university-platform"
VENV_PATH="$REPO_PATH/backend/venv"

echo "🚀 Starting deployment..."

# Pull latest code
cd $REPO_PATH
git pull origin main

# Backend deployment
echo "📦 Installing backend dependencies..."
source $VENV_PATH/bin/activate
cd backend
pip install -r requirements.txt --upgrade

echo "🔄 Running migrations..."
python manage.py migrate

echo "📝 Collecting static files..."
python manage.py collectstatic --noinput

# Restart Django service
echo "🔄 Restarting Django service..."
sudo systemctl restart university-platform-web
sudo systemctl restart university-platform-worker

# Frontend deployment
echo "📦 Building frontend..."
cd ../frontend
npm install
npm run build

echo "🔄 Restarting frontend service..."
sudo systemctl restart university-platform-web

# Health check
echo "✅ Performing health check..."
curl -f http://localhost/api/v1/auth/user/profile/ || echo "⚠️  API not responding yet"

echo "✅ Deployment completed successfully!"
