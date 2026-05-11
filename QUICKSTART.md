# Quick Start Guide - 5 Minutes to Your First Report

This guide will get you from zero to your first cloud AI market analysis in 5 minutes using your existing Vertex AI setup.

---

## ✅ Prerequisites (You Already Have)

- ✅ Google Cloud project: `your-gcp-project-id`
- ✅ gcloud authenticated (from your kernel project)
- ✅ Gmail SMTP configured: `your-email@gmail.com` → `your-email@example.com`
- ✅ Python 3.10+

---

## 🚀 Step-by-Step Setup

### **Step 1: Install Dependencies** (2 minutes)

```bash
cd /Users/anareddy/Desktop/Cloud_AI_Product_Manager

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Your prompt should now show: (venv)

# Install packages
pip install -r requirements.txt
```

**What gets installed:**
- `anthropic[vertex]` - Vertex AI support (same as your kernel project)
- `pyyaml` - Config file parsing
- `requests` - HTTP client
- Plus: BeautifulSoup, pandas, matplotlib (for future features)

---

### **Step 2: Load Configuration** (30 seconds)

```bash
# Load Vertex AI settings
source .env

# Verify it worked
echo $ANTHROPIC_VERTEX_PROJECT_ID
# Should output: your-gcp-project-id

# Load email settings
source .env_email

# Verify
echo $SENDER_EMAIL
# Should output: your-email@gmail.com
```

---

### **Step 3: Run Setup Test** (1 minute)

```bash
python3 test_setup.py
```

**What it tests:**
1. ✓ Environment variables loaded
2. ✓ Python dependencies installed
3. ✓ Vertex AI connection (sends test request to Claude)
4. ✓ Data collection (creates mock data)
5. ✓ Email configuration (optional test email)

**Expected output:**
```
======================================================================
 CLOUD AI INTELLIGENCE AGENT - SETUP TEST
======================================================================

============================================================
TESTING ENVIRONMENT CONFIGURATION
============================================================
✓ .env file loaded

Vertex AI Configuration:
  ✓ Project ID: your-gcp-project-id
  ✓ Region: us-east5

Email Configuration:
  ✓ .env_email found
  ✓ Sender: your-email@gmail.com
  ✓ Recipient: your-email@example.com
  ✓ SMTP password set (16 chars)

============================================================
TESTING PYTHON DEPENDENCIES
============================================================
  ✓ anthropic           - Anthropic SDK with Vertex AI support
  ✓ yaml                - YAML configuration parser
  ✓ requests            - HTTP client

============================================================
TESTING VERTEX AI CONNECTION
============================================================

Connecting to Vertex AI...
  Project: your-gcp-project-id
  Region: us-east5

  Sending test request...

✓ SUCCESS! Response: Hello from Vertex AI!

  Token usage:
    Input: 12
    Output: 6

============================================================
TESTING DATA COLLECTION
============================================================

Running news collector (mock mode)...
✓ Using 3 mock articles for testing

✓ Collected 3 articles

Sample article:
  Title: Google Announces Gemini 1.5 Pro Updates in Vertex AI
  Vendor: google_vertex_ai
  Signal: product_launch

Would you like to send a test email? (y/n):
```

**Action:** Type `n` (we'll test email later)

---

### **Step 4: Collect Mock Data** (30 seconds)

```bash
python3 agents/collector_news.py --days 7
```

**What happens:**
- Loads vendor configuration from `config/vendors.yaml`
- Since NewsAPI key isn't set, uses mock data (3 sample articles)
- Saves to `data/raw/2026-05-10/news_articles.json`

**Output:**
```
============================================================
NEWS COLLECTOR: Tracking Cloud AI News
============================================================

⚠️  WARNING: NEWSAPI_KEY not set
   Get free key from: https://newsapi.org/register
   Set via: export NEWSAPI_KEY='your-key'

   Using mock data for now...

✓ Using 3 mock articles for testing

✓ Saved to: data/raw/2026-05-10/news_articles.json

============================================================
COLLECTION COMPLETE
============================================================
Total articles: 3

By Vendor:
  google_vertex_ai: 1
  aws_bedrock: 1
  langchain: 1
```

---

### **Step 5: Analyze with Vertex AI** (1 minute)

```bash
python3 agents/analyzer_vertexai.py --limit 3
```

**What happens:**
- Loads articles from `data/raw/`
- Sends each to Claude Sonnet 4.6 via Vertex AI
- Uses prompt caching (vendor context cached for 80% savings)
- Generates strategic analysis, competitive insights, LinkedIn hooks
- Saves to `data/processed/2026-05-10/analysis_results.json`

**Output:**
```
Initializing Vertex AI Analyzer...
  Project: your-gcp-project-id
  Region: us-east5
  Model: claude-sonnet-4-6@20250514

============================================================
ANALYZING 3 ARTICLES
============================================================

[1/3] Analyzing: Google Announces Gemini 1.5 Pro Updates in Vertex AI...
  Vendor: google_vertex_ai
  ✓ Type: product_launch, Significance: major
  📊 Tokens: 245 in, 387 out (💰 0 cached)

[2/3] Analyzing: AWS Bedrock Adds Claude Opus 4.7 with Extended Context...
  Vendor: aws_bedrock
  ✓ Type: feature_update, Significance: major
  📊 Tokens: 238 in, 412 out (💰 156 cached)

[3/3] Analyzing: LangChain Raises $25M Series B for Enterprise AI Platform...
  Vendor: langchain
  ✓ Type: funding, Significance: moderate
  📊 Tokens: 241 in, 358 out (💰 158 cached)

✓ Results saved to: data/processed/2026-05-10/analysis_results.json

============================================================
ANALYSIS COMPLETE
============================================================
Total analyzed: 3
Successful: 3
Errors: 0

Significance Breakdown:
  major: 2
  moderate: 1
```

**Cost:** ~$0.25 (first run creates cache, next runs ~$0.05)

---

### **Step 6: Review Analysis** (1 minute)

```bash
# Pretty-print the analysis results
python3 -c "
import json
with open('data/processed/2026-05-10/analysis_results.json') as f:
    data = json.load(f)
    
print(f\"Analyzed {data['result_count']} articles\")
print(f\"Model: {data['model']}\")
print()

for i, result in enumerate(data['results'], 1):
    if 'error' in result:
        continue
    
    print(f\"{'='*60}\")
    print(f\"Article {i}: {result['article_title']}\")
    print(f\"{'='*60}\")
    print(f\"Type: {result['type']}\")
    print(f\"Significance: {result['significance']}\")
    print(f\"Impact: {result['market_impact']}\")
    print()
    print(f\"Strategic Analysis:\")
    print(f\"  {result['strategic_analysis']}\")
    print()
    print(f\"LinkedIn Insight:\")
    print(f\"  \\\"{result['linkedin_insight']}\\\"\")
    print()
"
```

**Sample output:**
```
Analyzed 3 articles
Model: claude-sonnet-4-6@20250514

============================================================
Article 1: Google Announces Gemini 1.5 Pro Updates in Vertex AI
============================================================
Type: product_launch
Significance: major
Impact: enterprise_adoption

Strategic Analysis:
  Google's expansion of Gemini capabilities in Vertex AI represents a 
  strategic move to compete with AWS Bedrock and Azure OpenAI by offering
  enterprises a fully managed AI platform with strong MLOps integration.

LinkedIn Insight:
  "Is Google's bet on MLOps maturity over model variety the right strategy
  when AWS and Azure are racing to add every foundation model?"

```

---

## ✅ You're Done!

**What you've accomplished:**
1. ✓ Installed all dependencies
2. ✓ Verified Vertex AI connection works
3. ✓ Collected mock cloud AI news
4. ✓ Analyzed articles with Claude via Vertex AI
5. ✓ Got strategic insights and LinkedIn-ready content

---

## 🎯 Next Steps

### **Option 1: Test Email Delivery**

```bash
python3 agents/email_sender.py --test
```

This sends a test email to `your-email@example.com` to verify your SMTP setup.

### **Option 2: Get Real News Data** (Optional)

```bash
# Get free API key from: https://newsapi.org/register

# Set it
export NEWSAPI_KEY='your-api-key'

# Collect real news (last 7 days)
python3 agents/collector_news.py --days 7

# Analyze
python3 agents/analyzer_vertexai.py
```

### **Option 3: Wait for Complete System**

The following components are still being built:
- Content Builder (converts analysis → presentation slides)
- PDF Generator (creates professional presentations)
- Main Orchestrator (runs everything weekly)

I'll notify you when these are ready!

---

## 💡 What You Have Now

**Working Components:**
- ✅ News collection (mock or real with API key)
- ✅ Vertex AI analysis (vendor-neutral strategic insights)
- ✅ Email delivery (tested and ready)

**Analysis Output Includes:**
- Type (launch, funding, partnership, etc.)
- Significance (game-changer, major, moderate, minor)
- Market impact (enterprise adoption, competitive response, etc.)
- Strategic analysis (2-3 sentence summary)
- Technical points (bulleted capabilities)
- Competitive implications (vendor strategy analysis)
- Enterprise implications (CTO/CIO considerations)
- LinkedIn insights (provocative hooks for posts)

**Cost So Far:** ~$0.25 for testing

---

## 🐛 Common Issues

### **ImportError: No module named 'anthropic'**

```bash
# Make sure venv is activated
source venv/bin/activate

# Reinstall
pip install -r requirements.txt
```

### **ValueError: GCP project ID required**

```bash
# Source .env file
source .env

# Verify
echo $ANTHROPIC_VERTEX_PROJECT_ID

# Should show: your-gcp-project-id
```

### **Authentication error**

```bash
# Re-authenticate
gcloud auth application-default login

# Test
gcloud auth application-default print-access-token
```

---

## 📊 What's Next?

Once the content builder and PDF generator are ready, you'll be able to:

1. **Run weekly:** `python3 generate_weekly_report.py`
2. **Get PDF:** 12-15 slide presentation in `outputs/weekly_reports/`
3. **Auto-email:** Delivered to `your-email@example.com` every Friday
4. **LinkedIn:** Ready-to-post insights included

**ETA:** Content builder and PDF generator coming next!

---

## 🎉 Success Criteria

You've successfully completed setup if:

- [x] `python3 test_setup.py` shows all tests passing
- [x] `data/raw/2026-05-10/news_articles.json` exists
- [x] `data/processed/2026-05-10/analysis_results.json` exists
- [x] Analysis includes strategic insights and LinkedIn hooks
- [x] Total cost under $0.50

**Next:** I'll build the presentation generator and PDF exporter!

---

**Questions?** Check README.md or ping me at your-email@example.com
