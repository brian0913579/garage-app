#!/bin/bash

# Garage Door Control App - Google Cloud Deployment Script

echo "🚀 Deploying Garage Door Control App to Google Cloud App Engine"

# Check if gcloud is installed
if ! command -v gcloud &> /dev/null; then
    echo "❌ Error: Google Cloud SDK not found. Please install it first."
    echo "   Visit: https://cloud.google.com/sdk/docs/install"
    exit 1
fi

# Check if user is authenticated
if ! gcloud auth list --filter=status:ACTIVE --format="value(account)" | head -n 1 > /dev/null; then
    echo "❌ Error: No active Google Cloud authentication found."
    echo "   Please run: gcloud auth login"
    exit 1
fi

# Check if app.yaml exists
if [ ! -f "app.yaml" ]; then
    echo "❌ Error: app.yaml not found. Make sure you're in the project directory."
    exit 1
fi

# Warn about environment variables
echo "⚠️  Before deploying, make sure you have updated the environment variables in app.yaml:"
echo "   - MQTT_BROKER"
echo "   - MQTT_USERNAME" 
echo "   - MQTT_PASSWORD"
echo "   - SECRET_KEY"
echo ""

# Ask for confirmation
read -p "Have you updated the environment variables in app.yaml? (y/N): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Deployment cancelled. Please update app.yaml first."
    exit 1
fi

# Get current project
PROJECT_ID=$(gcloud config get-value project)
echo "📋 Current project: $PROJECT_ID"

# Deploy to App Engine
echo "🚀 Starting deployment..."
gcloud app deploy --quiet

if [ $? -eq 0 ]; then
    echo "✅ Deployment successful!"
    echo "🌐 Your garage door control app is now live at:"
    gcloud app browse --no-launch-browser
    echo ""
    echo "📊 You can monitor your app with:"
    echo "   gcloud app logs tail -s default"
else
    echo "❌ Deployment failed. Please check the error messages above."
    exit 1
fi
