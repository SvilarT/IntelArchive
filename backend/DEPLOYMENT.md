# Declassified Intelligence Platform - Production Deployment Guide

## Overview
This guide covers production deployment of the automated document discovery and analysis system.

## Prerequisites
- Linux server (Ubuntu 20.04+ recommended)
- Python 3.9+
- MongoDB 4.4+
- Node.js 18+
- Supervisor (for process management)

## Environment Variables

Create `/app/backend/.env`:
```bash
MONGO_URL=mongodb://localhost:27017
DB_NAME=declassified_intelligence
CORS_ORIGINS=*

# AI Analysis
EMERGENT_LLM_KEY=your_emergent_key_here

# Notifications (Optional)
RESEND_API_KEY=your_resend_key_here
TWILIO_ACCOUNT_SID=your_twilio_sid_here
TWILIO_AUTH_TOKEN=your_twilio_token_here
TWILIO_PHONE_NUMBER=+1234567890

# Application URL
APP_URL=https://your-domain.com
```

## Installation

### 1. Install Dependencies
```bash
cd /app/backend
pip install -r requirements.txt

cd /app/frontend
yarn install
```

### 2. Seed Initial Database
```bash
cd /app/backend
python seed_database.py
```

### 3. Install Crawler Service
```bash
cd /app/backend
chmod +x install_service.sh
./install_service.sh
```

### 4. Start Services
```bash
# Start backend
sudo supervisorctl restart backend

# Start frontend
sudo supervisorctl restart frontend

# Start crawler service
sudo systemctl start declassified-crawler
```

## Crawler Configuration

### Manual Crawl
```bash
cd /app/backend

# Crawl with analysis
python run_crawler.py --docs-per-source 5 --analyze

# Analyze existing documents only
python run_crawler.py --analyze-only
```

### Scheduled Crawling
The system includes two methods for scheduled crawling:

#### Option 1: Systemd Service (Recommended)
```bash
sudo systemctl start declassified-crawler
sudo systemctl enable declassified-crawler
```

This runs the APScheduler-based crawler that:
- Crawls every 6 hours automatically
- Generates daily summaries at 9 AM
- Handles failures gracefully
- Logs to systemd journal

#### Option 2: Cron Jobs
Cron jobs are automatically installed by `install_service.sh`:
- Every 6 hours: Full crawl and analysis
- Daily at 9 AM: Generate summary
- Weekly on Sunday: Cleanup old notifications

## Monitoring

### View Crawler Logs
```bash
# Systemd service logs
sudo journalctl -u declassified-crawler -f

# Cron job logs
tail -f /var/log/declassified-crawler.log
tail -f /var/log/declassified-digest.log
```

### Check Crawler Status
```bash
# Via API
curl https://your-domain.com/api/crawl/stats

# Via systemd
sudo systemctl status declassified-crawler
```

### Admin Dashboard
Access at: `https://your-domain.com/admin/crawler`

## Notification Setup

### Email Notifications (Resend)
1. Sign up at https://resend.com
2. Get API key
3. Add to `.env`: `RESEND_API_KEY=re_...`
4. Verify sender domain

### SMS Notifications (Twilio)
1. Sign up at https://twilio.com
2. Get Account SID and Auth Token
3. Purchase phone number
4. Add credentials to `.env`

## User Subscriptions

### Subscribe User to Notifications
```bash
curl -X POST "https://your-domain.com/api/users/subscribe" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "name": "John Analyst",
    "subscription_type": "interest_level",
    "value": "9.0+",
    "notification_method": "email"
  }'
```

### Subscription Types
- `agency`: Subscribe to specific agency (e.g., "CIA", "NSA")
- `topic`: Subscribe to topics (e.g., "Cold War", "Surveillance")
- `interest_level`: Subscribe to high ratings (e.g., "9.0+")

### Notification Methods
- `email`: Email only
- `sms`: SMS only
- `both`: Both email and SMS

## Document Sources

The crawler supports 25+ government sources:

### Intelligence Agencies
- CIA Reading Room
- NSA Declassified Archives
- FBI Vault
- DHS FOIA Library
- DEA Reading Room
- ATF Electronic Reading Room
- ICE FOIA Library

### Federal Departments
- State Department FOIA
- Department of Defense
- Department of Justice
- Treasury Department
- Commerce Department
- Energy Department (OpenNet)
- Veterans Affairs

### Independent Agencies
- National Archives (NARA)
- Presidential Libraries
- Library of Congress
- NASA Historical Archives
- SEC FOIA Services
- FTC Public Records
- EPA Freedom of Information
- NRC Public Documents
- SSA FOIA

### Academic Archives
- National Security Archive (GWU)
- Cold War International History Project
- USAID Development Clearinghouse

## Performance Optimization

### Parallel Crawling
By default, all sources are crawled in parallel for maximum performance.

### Rate Limiting
Adjust documents per source to respect server limits:
```bash
python run_crawler.py --docs-per-source 3
```

### Database Indexing
```javascript
// Connect to MongoDB
use declassified_intelligence

// Create indexes
db.documents.createIndex({ "interest_rating": -1 })
db.documents.createIndex({ "created_at": -1 })
db.documents.createIndex({ "agency": 1 })
db.documents.createIndex({ "tags": 1 })
db.documents.createIndex({ "title": "text", "summary": "text" })

db.notifications.createIndex({ "notified_at": -1 })
db.notifications.createIndex({ "document_id": 1 })

db.subscriptions.createIndex({ "user_id": 1 })
db.subscriptions.createIndex({ "subscription_type": 1, "value": 1 })
```

## Backup and Maintenance

### Database Backup
```bash
# Backup
mongodump --db declassified_intelligence --out /backup/$(date +%Y%m%d)

# Restore
mongorestore --db declassified_intelligence /backup/20260305
```

### Log Rotation
```bash
# Add to /etc/logrotate.d/declassified
/var/log/declassified-*.log {
    daily
    rotate 30
    compress
    delaycompress
    notifempty
    create 0644 root root
}
```

## Troubleshooting

### Crawler Not Running
```bash
# Check systemd status
sudo systemctl status declassified-crawler

# View recent logs
sudo journalctl -u declassified-crawler -n 100

# Restart service
sudo systemctl restart declassified-crawler
```

### No Notifications Sent
1. Check API keys in `.env`
2. Verify email/SMS provider credentials
3. Check notification service logs
4. Ensure high-interest documents exist (9.0+ rating)

### Database Issues
```bash
# Check MongoDB status
sudo systemctl status mongodb

# Connect to database
mongo declassified_intelligence

# Check document count
db.documents.count()
```

## Security Considerations

1. **API Keys**: Never commit `.env` file to version control
2. **Rate Limiting**: Implement API rate limiting for production
3. **Authentication**: Add user authentication for subscriptions
4. **HTTPS**: Always use HTTPS in production
5. **Database**: Secure MongoDB with authentication
6. **Firewall**: Restrict access to backend ports

## Scaling

### Horizontal Scaling
- Deploy multiple crawler instances
- Use message queue (RabbitMQ/Redis) for coordination
- Load balance frontend servers
- MongoDB replica set for high availability

### Vertical Scaling
- Increase crawler parallelism
- Optimize database queries
- Cache frequently accessed documents
- Use CDN for static assets

## Support

For issues or questions:
- Check logs: `sudo journalctl -u declassified-crawler -f`
- Review admin dashboard: `/admin/crawler`
- Monitor API: `/api/crawl/stats`