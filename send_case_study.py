#!/usr/bin/env python3
"""
Send the Cloud AI Intelligence Agent case study via email.
"""

import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from pathlib import Path
from datetime import datetime


def load_environment():
    """Load environment variables from .env_email."""
    env_email = Path(".env_email")
    if env_email.exists():
        with open(env_email) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.replace('export ', '').strip()
                    value = value.strip().strip('"').strip("'")
                    os.environ[key] = value


def send_case_study():
    """Send case study PDF via email."""

    load_environment()

    # Email configuration
    sender_email = os.getenv('SENDER_EMAIL') or os.getenv('EMAIL_SENDER')
    recipient_email = os.getenv('RECIPIENT_EMAIL') or os.getenv('EMAIL_RECIPIENT')
    smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
    smtp_port = int(os.getenv('SMTP_PORT', '587'))
    smtp_password = os.getenv('SMTP_PASSWORD', '')

    if not sender_email or not recipient_email:
        print("Error: SENDER_EMAIL and RECIPIENT_EMAIL must be set in .env_email")
        return False

    if not smtp_password:
        print("Error: SMTP_PASSWORD not set in .env_email")
        return False

    # PDF file
    pdf_file = Path("outputs/Cloud_AI_Intelligence_Agent_Case_Study.pdf")
    if not pdf_file.exists():
        print(f"Error: PDF file not found: {pdf_file}")
        return False

    # Create message
    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = recipient_email
    msg['Subject'] = "Cloud AI Intelligence Agent - Complete Project Case Study"

    # Email body
    body = f"""Hello,

Please find attached the complete case study for the Cloud AI Intelligence Agent project.

**PROJECT OVERVIEW:**
This document details the agentic AI system built for automated weekly cloud AI market intelligence, including:

• Business problem and solution approach
• Complete agentic architecture (7 specialized agents)
• Technical stack and implementation roadmap
• ROI analysis: $24,860/year time savings (2,181% ROI)
• Key agentic design patterns with code examples
• Results, metrics, and future roadmap

**SYSTEM STATUS:**
✓ Production-ready (mock mode)
✓ Friday automation configured
✓ Email delivery working
✓ Ready for real AI when available

**CURRENT CAPABILITIES:**
- Weekly cloud AI market news collection
- Vendor-neutral strategic analysis
- LinkedIn-ready insights and decision frameworks
- Automated email reports every Friday at 2 PM

The system is designed to work within corporate Vertex AI constraints and uses a mock-first approach for reliability.

Best regards,
Cloud AI Intelligence Agent
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

    msg.attach(MIMEText(body, 'plain'))

    # Attach PDF
    with open(pdf_file, 'rb') as f:
        pdf_attachment = MIMEApplication(f.read(), _subtype='pdf')
        pdf_attachment.add_header(
            'Content-Disposition',
            'attachment',
            filename='Cloud_AI_Intelligence_Agent_Case_Study.pdf'
        )
        msg.attach(pdf_attachment)

    # Send email
    try:
        print(f"\nSending case study to {recipient_email}...")
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.login(sender_email, smtp_password)
            server.send_message(msg)

        print(f"✓ Case study successfully emailed to {recipient_email}")
        print(f"✓ Attachment: {pdf_file.name} ({pdf_file.stat().st_size // 1024} KB)")
        return True

    except Exception as e:
        print(f"✗ Error sending email: {e}")
        return False


if __name__ == "__main__":
    print("="*70)
    print("CLOUD AI INTELLIGENCE AGENT - CASE STUDY DELIVERY")
    print("="*70)

    success = send_case_study()

    if success:
        print("\n" + "="*70)
        print("DELIVERY COMPLETE")
        print("="*70)
        print("\nThe comprehensive project case study has been delivered.")
        recipient = os.getenv('RECIPIENT_EMAIL') or os.getenv('EMAIL_RECIPIENT', 'your configured email')
        print(f"Check your email at {recipient}")
    else:
        print("\n" + "="*70)
        print("DELIVERY FAILED")
        print("="*70)
        print("\nPlease check the error messages above.")
