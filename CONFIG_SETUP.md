# Configuration Setup Guide

This guide explains how to configure the Cloud AI Intelligence Agent for your environment.

## Quick Setup (3 Steps)

### 1. Configure Environment Variables

```bash
# Copy template files
cp .env.example .env
cp .env_email.example .env_email
cp config/email_config.json.example config/email_config.json

# Edit with your values
nano .env
nano .env_email
nano config/email_config.json
```

### 2. Set Up Your AI Provider

Choose ONE of the following:

#### Option A: Mock Mode (No API needed - Default)
✓ Works out of the box  
✓ No configuration required  
✓ Perfect for testing  
✓ Uses template-based analysis  

**No changes needed - runs immediately!**

#### Option B: Google Vertex AI
```bash
# Edit .env
export ANTHROPIC_VERTEX_PROJECT_ID=your-gcp-project-id
export GOOGLE_CLOUD_PROJECT=your-gcp-project-id
export GOOGLE_CLOUD_REGION=us-east5

# Authenticate
gcloud auth application-default login

# Update weekly_report_mock.py line 59:
# from agents.analyzer_mock import CloudAIMarketAnalyzerMock
# TO:
# from agents.analyzer_gemini import CloudAIMarketAnalyzerGemini
# OR:
# from agents.analyzer_vertexai import CloudAIMarketAnalyzer
```

#### Option C: Anthropic Direct API
```bash
# Get API key: https://console.anthropic.com/
# Edit .env
export ANTHROPIC_API_KEY=your-api-key

# Update weekly_report_mock.py line 59:
# from agents.analyzer_mock import CloudAIMarketAnalyzerMock
# TO:
# from agents.analyzer_anthropic import CloudAIMarketAnalyzer
```

### 3. Configure Email Delivery

#### For Gmail (Recommended):

1. **Generate App Password** (NOT your regular password):
   - Go to: https://myaccount.google.com/apppasswords
   - Create app password for "Mail"
   - Copy the 16-character password

2. **Edit `.env_email`**:
   ```bash
   export SMTP_SERVER="smtp.gmail.com"
   export SMTP_PORT="587"
   export SENDER_EMAIL="your-email@gmail.com"
   export RECIPIENT_EMAIL="recipient@example.com"
   export SMTP_PASSWORD="your-app-password"  # 16-char from step 1
   ```

#### For Other Providers:

**Outlook/Hotmail:**
```bash
export SMTP_SERVER="smtp-mail.outlook.com"
export SMTP_PORT="587"
```

**Yahoo:**
```bash
export SMTP_SERVER="smtp.mail.yahoo.com"
export SMTP_PORT="587"
```

**SendGrid:**
```bash
export SMTP_SERVER="smtp.sendgrid.net"
export SMTP_PORT="587"
export SENDER_EMAIL="apikey"  # Literally the word "apikey"
export SMTP_PASSWORD="your-sendgrid-api-key"
```

---

## Optional: News Data Source

By default, the system uses **mock news data**. To get real cloud AI news:

```bash
# Get free API key: https://newsapi.org/register
# Edit .env
export NEWSAPI_KEY="your-newsapi-key"
```

The system automatically switches from mock to real data when a valid API key is present.

---

## Optional: Automation Setup

To run automatically every Friday at 2 PM:

```bash
chmod +x setup_automation.sh
./setup_automation.sh
```

**Verify it's running:**
```bash
launchctl list | grep cloudai
```

**Check logs:**
```bash
tail -f logs/weekly_report.log
```

---

## Configuration Files Reference

### `.env` - AI Provider Configuration
- `ANTHROPIC_VERTEX_PROJECT_ID` - Your GCP project ID (for Vertex AI)
- `GOOGLE_CLOUD_REGION` - GCP region (default: us-east5)
- `NEWSAPI_KEY` - Optional: Real news data
- `ANTHROPIC_API_KEY` - Optional: Direct Anthropic API

### `.env_email` - Email Configuration
- `SENDER_EMAIL` - Your email address
- `RECIPIENT_EMAIL` - Where to send reports
- `SMTP_SERVER` - SMTP server hostname
- `SMTP_PORT` - SMTP port (usually 587)
- `SMTP_PASSWORD` - App password or SMTP password

### `config/email_config.json` - Email Defaults
```json
{
  "smtp_server": "smtp.gmail.com",
  "smtp_port": 587,
  "sender_email": "your-email@gmail.com",
  "recipient_email": "recipient@example.com"
}
```

### `config/vendors.yaml` - Vendor Tracking
- Edit to add/remove cloud AI vendors to track
- Customize keywords and RSS feeds
- No secrets in this file - safe to commit

---

## Security Notes

### Files That ARE Committed:
- ✅ `.env.example` - Template with placeholders
- ✅ `.env_email.example` - Template with placeholders
- ✅ `config/email_config.json.example` - Template
- ✅ `config/vendors.yaml` - Public vendor data

### Files That are NOT Committed (.gitignore):
- ❌ `.env` - Your actual configuration
- ❌ `.env_email` - Your actual email config
- ❌ `config/email_config.json` - Your actual email settings
- ❌ `logs/` - Log files
- ❌ `outputs/` - Generated reports
- ❌ `*.key`, `*.pem` - Any credential files

**Never commit files with real passwords, API keys, or personal emails!**

---

## Verification

Test your setup:

```bash
# Test the complete system
python3 weekly_report_mock.py

# What should happen:
# 1. Collects news (mock or real)
# 2. Analyzes with AI (mock or real)
# 3. Generates report
# 4. Emails to your configured address
```

**Expected output:**
```
WEEKLY CLOUD AI MARKET INTELLIGENCE REPORT (MOCK MODE)
======================================================================
✓ Articles collected: 3
✓ Articles analyzed: 3
✓ Report saved: outputs/weekly_reports/report_2026-05-11.txt
✓ Email sent: Yes
```

Check your email for the report!

---

## Troubleshooting

### Email Not Sending?
1. **Gmail:** Did you use an App Password (not regular password)?
2. **2FA:** App passwords only work if 2FA is enabled
3. **Firewall:** Check if port 587 is blocked
4. **Test:** Try `python3 test_setup.py` to debug

### AI Analysis Failing?
1. **Vertex AI:** Run `gcloud auth application-default login`
2. **API Key:** Check if key is set correctly in `.env`
3. **Fallback:** Use mock mode (no API needed)

### No News Data?
1. **Mock mode:** Works without any API key
2. **Real data:** Get free NewsAPI key from https://newsapi.org/register
3. **Check:** Run `python3 -c "import os; print(os.getenv('NEWSAPI_KEY'))"`

---

## Support

- **Issues:** Open on GitHub
- **Documentation:** See README.md
- **Examples:** Check QUICKSTART.md
- **Corporate:** See CORPORATE_SOLUTION.md for enterprise options

---

## Next Steps

Once configured:

1. **Test:** `python3 weekly_report_mock.py`
2. **Automate:** `./setup_automation.sh`
3. **Customize:** Edit `config/vendors.yaml` to track your vendors
4. **Upgrade:** Switch from mock to real AI when ready

**Your Friday intelligence agent is ready!** 🚀
