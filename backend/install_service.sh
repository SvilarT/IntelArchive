#!/bin/bash
# Installation script for Declassified Intelligence Crawler

set -e

echo "Installing Declassified Intelligence Crawler Service..."

# Copy systemd service file
echo "Copying service file..."
sudo cp /app/backend/declassified-crawler.service /etc/systemd/system/

# Reload systemd
echo "Reloading systemd..."
sudo systemctl daemon-reload

# Enable service
echo "Enabling service..."
sudo systemctl enable declassified-crawler.service

# Install cron jobs
echo "Installing cron jobs..."
crontab -l > /tmp/current_crontab 2>/dev/null || true
cat /app/backend/crontab.txt >> /tmp/current_crontab
crontab /tmp/current_crontab
rm /tmp/current_crontab

# Create log directory
echo "Creating log directory..."
sudo mkdir -p /var/log/declassified
sudo chown -R $USER:$USER /var/log/declassified

echo ""
echo "Installation complete!"
echo ""
echo "To start the crawler service:"
echo "  sudo systemctl start declassified-crawler"
echo ""
echo "To check status:"
echo "  sudo systemctl status declassified-crawler"
echo ""
echo "To view logs:"
echo "  sudo journalctl -u declassified-crawler -f"
echo ""
echo "Cron jobs have been installed and will run automatically."
echo ""