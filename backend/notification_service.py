import os
import logging
from typing import List, Dict, Any
from datetime import datetime
import resend
from twilio.rest import Client
from jinja2 import Template

logger = logging.getLogger(__name__)

class NotificationService:
    """
    Handles email and SMS notifications for high-interest documents.
    """
    
    def __init__(self):
        # Resend for email
        self.resend_api_key = os.environ.get('RESEND_API_KEY')
        if self.resend_api_key:
            resend.api_key = self.resend_api_key
        
        # Twilio for SMS
        self.twilio_account_sid = os.environ.get('TWILIO_ACCOUNT_SID')
        self.twilio_auth_token = os.environ.get('TWILIO_AUTH_TOKEN')
        self.twilio_phone = os.environ.get('TWILIO_PHONE_NUMBER')
        
        if self.twilio_account_sid and self.twilio_auth_token:
            self.twilio_client = Client(self.twilio_account_sid, self.twilio_auth_token)
        else:
            self.twilio_client = None
    
    async def send_email_notification(self, 
                                     to_email: str, 
                                     document: Dict[str, Any],
                                     user_name: str = "Intelligence Analyst") -> bool:
        """Send email notification for high-interest document."""
        
        if not self.resend_api_key:
            logger.warning("Resend API key not configured. Skipping email notification.")
            return False
        
        try:
            # Email template
            html_template = Template("""
<!DOCTYPE html>
<html>
<head>
    <style>
        body { font-family: 'Inter', Arial, sans-serif; background-color: #050505; color: #E5E5E5; margin: 0; padding: 20px; }
        .container { max-width: 600px; margin: 0 auto; background-color: #0A0A0A; border: 1px solid rgba(255, 255, 255, 0.1); }
        .header { background-color: #FF3B30; padding: 30px; text-align: center; }
        .header h1 { color: white; margin: 0; font-size: 24px; text-transform: uppercase; letter-spacing: 2px; }
        .alert-badge { background-color: rgba(255, 59, 48, 0.2); border: 1px solid #FF3B30; padding: 8px 16px; display: inline-block; margin: 20px 0; font-size: 11px; letter-spacing: 2px; }
        .content { padding: 30px; }
        .document-title { font-size: 22px; font-weight: bold; margin: 20px 0; line-height: 1.4; }
        .rating-box { background-color: rgba(255, 59, 48, 0.1); border: 2px solid #FF3B30; padding: 20px; text-align: center; margin: 20px 0; }
        .rating-number { font-size: 48px; font-weight: bold; color: #FF3B30; margin: 0; }
        .rating-label { font-size: 12px; color: #999; text-transform: uppercase; letter-spacing: 2px; }
        .metadata { background-color: rgba(255, 255, 255, 0.05); padding: 15px; margin: 20px 0; }
        .metadata-item { margin: 8px 0; font-size: 14px; }
        .summary { line-height: 1.8; color: #CCC; margin: 20px 0; }
        .cta-button { display: inline-block; background-color: #FF3B30; color: white; padding: 15px 40px; text-decoration: none; text-transform: uppercase; letter-spacing: 2px; font-size: 12px; font-weight: bold; margin: 20px 0; }
        .footer { background-color: rgba(255, 255, 255, 0.05); padding: 20px; text-align: center; font-size: 12px; color: #666; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔥 HIGH INTEREST ALERT</h1>
            <div class="alert-badge">INTELLIGENCE DISCOVERY</div>
        </div>
        
        <div class="content">
            <p style="color: #999;">Hello {{ user_name }},</p>
            
            <p style="color: #CCC;">A highly significant declassified document has been discovered and analyzed:</p>
            
            <h2 class="document-title">{{ document.title }}</h2>
            
            <div class="rating-box">
                <div class="rating-number">{{ document.interest_rating }}</div>
                <div class="rating-label">Interest Rating</div>
            </div>
            
            <div class="metadata">
                <div class="metadata-item"><strong>Agency:</strong> {{ document.agency }}</div>
                <div class="metadata-item"><strong>Date:</strong> {{ document.date }}</div>
                <div class="metadata-item"><strong>Repository:</strong> {{ document.archive_repository }}</div>
                <div class="metadata-item"><strong>Classification:</strong> {{ document.tags | join(', ') }}</div>
            </div>
            
            <div class="summary">
                <strong>Key Revelation:</strong><br>
                {{ document.summary[:300] }}...
            </div>
            
            <center>
                <a href="{{ app_url }}/document/{{ document.id }}" class="cta-button">
                    VIEW FULL ANALYSIS →
                </a>
            </center>
        </div>
        
        <div class="footer">
            <p>You received this alert because you subscribed to high-interest document notifications.</p>
            <p>The Black Box | Declassified Intelligence Platform</p>
        </div>
    </div>
</body>
</html>
            """)
            
            app_url = os.environ.get('APP_URL', 'https://declassified-feed-21.preview.emergentagent.com')
            
            html_content = html_template.render(
                user_name=user_name,
                document=document,
                app_url=app_url
            )
            
            # Send email via Resend
            params = {
                "from": "The Black Box <alerts@declassified.intel>",
                "to": [to_email],
                "subject": f"🔥 HIGH INTEREST: {document['title'][:60]}...",
                "html": html_content
            }
            
            email = resend.Emails.send(params)
            logger.info(f"Email sent to {to_email} for document: {document['title']}")
            return True
            
        except Exception as e:
            logger.error(f"Email notification error: {e}")
            return False
    
    async def send_sms_notification(self, 
                                    to_phone: str, 
                                    document: Dict[str, Any]) -> bool:
        """Send SMS notification for high-interest document."""
        
        if not self.twilio_client:
            logger.warning("Twilio not configured. Skipping SMS notification.")
            return False
        
        try:
            message_body = (
                f"🔥 HIGH INTEREST ALERT ({document['interest_rating']}/10)\\n\\n"
                f"{document['title'][:100]}...\\n\\n"
                f"Agency: {document['agency']}\\n"
                f"View: {os.environ.get('APP_URL', 'https://declassified-feed-21.preview.emergentagent.com')}/document/{document['id']}"
            )
            
            message = self.twilio_client.messages.create(
                body=message_body,
                from_=self.twilio_phone,
                to=to_phone
            )
            
            logger.info(f"SMS sent to {to_phone} for document: {document['title']}")
            return True
            
        except Exception as e:
            logger.error(f"SMS notification error: {e}")
            return False
    
    async def send_notification(self,
                               user: Dict[str, Any],
                               subscription: Dict[str, Any],
                               document: Dict[str, Any]) -> bool:
        """Send notification based on user preferences."""
        
        method = subscription.get('notification_method', 'email')
        
        if method == 'email':
            return await self.send_email_notification(
                user['email'],
                document,
                user.get('name', 'Intelligence Analyst')
            )
        elif method == 'sms':
            phone = user.get('phone')
            if phone:
                return await self.send_sms_notification(phone, document)
            else:
                logger.warning(f"User {user['id']} has SMS preference but no phone number")
                return False
        elif method == 'both':
            email_sent = await self.send_email_notification(
                user['email'],
                document,
                user.get('name', 'Intelligence Analyst')
            )
            phone = user.get('phone')
            sms_sent = await self.send_sms_notification(phone, document) if phone else False
            return email_sent or sms_sent
        
        return False


# Example notification templates
EMAIL_TEMPLATES = {
    "high_interest": {
        "subject": "🔥 HIGH INTEREST: {title}",
        "preview": "A {rating}/10 rated document has been discovered"
    },
    "daily_digest": {
        "subject": "📊 Daily Intelligence Digest - {date}",
        "preview": "{count} new documents analyzed"
    },
    "breaking": {
        "subject": "🚨 BREAKING: {title}",
        "preview": "Just declassified - {rating}/10 rating"
    }
}
