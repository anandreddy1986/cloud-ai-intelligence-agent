# Cloud AI Market Intelligence Agent System

An autonomous agentic system that monitors cloud AI markets, analyzes vendor strategies, and generates weekly PDF presentations with vendor-neutral insights for enterprise decision-makers.

**Perfect for:** Cloud AI Product Managers transitioning to enterprise AI provider roles who need to stay current on market dynamics and vendor positioning.

---

## 🎯 What It Does

Every Friday, this system:
1. 📰 **Collects** news from cloud AI vendors (Google, AWS, Azure, OpenAI, Anthropic, startups)
2. 🧠 **Analyzes** announcements using Claude via Google Vertex AI
3. 📊 **Generates** 12-15 slide vendor-neutral presentations
4. 📧 **Delivers** PDF reports to your email with LinkedIn-ready insights

**Example Output:**
- Weekly market pulse with vendor strategy analysis
- Competitive positioning matrices
- Enterprise implications and recommendations
- Provocative insights for LinkedIn posts

---

## ✅ Your Existing Setup (Reused)

This project leverages your **existing configuration** from the Kernel Publication project:

### **Vertex AI (Already Configured)** ✓
```bash
ANTHROPIC_VERTEX_PROJECT_ID=your-gcp-project-id
GOOGLE_CLOUD_REGION=us-east5
```
- ✅ No Anthropic API key needed
- ✅ Uses Google Cloud Default Credentials (gcloud auth)
- ✅ Same Vertex AI project as your kernel tracker

### **Email (Already Configured)** ✓
```bash
SENDER_EMAIL=your-email@gmail.com
RECIPIENT_EMAIL=your-email@example.com
SMTP_PASSWORD=[Your Gmail app password]
```
- ✅ Gmail SMTP already working
- ✅ Configuration copied from your kernel project

---

## 🚀 Quick Start (5 Minutes)

### **1. Install Dependencies**

```bash
cd /Users/anareddy/Desktop/Cloud_AI_Product_Manager

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### **2. Verify Configuration**

```bash
# Source your environment
source .env

# Verify Vertex AI settings
echo $ANTHROPIC_VERTEX_PROJECT_ID  # Should show: your-gcp-project-id

# Verify email settings
cat .env_email  # Should show your Gmail SMTP config
```

### **3. Test Everything**

```bash
# Run comprehensive test
python3 test_setup.py
```

This will test:
- ✅ Environment variables
- ✅ Python dependencies
- ✅ Vertex AI connection (sends test request to Claude)
- ✅ Data collection (mock mode)
- ✅ Email delivery (optional test email)

**Expected output:**
```
🎉 All tests passed! You're ready to run the weekly report.
```

### **4. Test Data Collection (Optional)**

```bash
# Collect mock news data (no API key needed)
python3 agents/collector_news.py --days 7

# Check output
ls -la data/raw/$(date +%Y-%m-%d)/
# Should see: news_articles.json
```

### **5. Test Analysis with Vertex AI**

```bash
# Analyze collected articles
python3 agents/analyzer_vertexai.py

# This will:
# - Load articles from data/raw/
# - Analyze with Claude Sonnet 4.6 via Vertex AI
# - Save results to data/processed/
# - Show token usage and caching stats
```

**Expected cost:** ~$0.10-0.30 for first run (creates cache), ~$0.02-0.05 for subsequent runs

---

## 📁 Project Structure

```
Cloud_AI_Product_Manager/
├── .env                          # Vertex AI configuration
├── .env_email                    # SMTP credentials (git-ignored)
├── .gitignore                    # Protects secrets
├── requirements.txt              # Python dependencies
│
├── config/
│   ├── vendors.yaml              # Cloud AI vendors to track
│   ├── email_config.json         # Email addresses
│   └── templates/                # Presentation templates (future)
│
├── agents/
│   ├── collector_news.py         # News collection agent
│   ├── collector_web.py          # Web scraping agent (TODO)
│   ├── collector_github.py       # GitHub trends agent (TODO)
│   ├── analyzer_vertexai.py      # Vertex AI analysis agent
│   ├── content_builder.py        # Presentation builder (TODO)
│   └── email_sender.py           # Email delivery agent
│
├── data/
│   ├── raw/YYYY-MM-DD/          # Collected news (git-ignored)
│   └── processed/YYYY-MM-DD/    # Analysis results (git-ignored)
│
├── outputs/
│   └── weekly_reports/          # Generated PDFs (git-ignored)
│
├── logs/                        # Execution logs (git-ignored)
├── test_setup.py                # Setup verification script
└── README.md                    # This file
```

---

## 🔧 Configuration Details

### **Vertex AI Authentication**

Your system uses **Google Cloud Application Default Credentials** (ADC). This means:

1. ✅ **Already authenticated** via `gcloud auth application-default login`
2. ✅ **No service account key** needed
3. ✅ **Same project** as your kernel tracker (`your-gcp-project-id`)

**To verify authentication:**
```bash
# Check if authenticated
gcloud auth application-default print-access-token

# Check current project
gcloud config get-value project

# Should output: your-gcp-project-id
```

### **Email Configuration**

Uses the same Gmail SMTP setup as your kernel project:

**Files:**
- `.env_email` - Contains SMTP password (git-ignored)
- `config/email_config.json` - Contains email addresses

**Format:**
```bash
# .env_email
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
export SENDER_EMAIL="your-email@gmail.com"
export RECIPIENT_EMAIL="your-email@example.com"
export SMTP_PASSWORD="your-gmail-app-password"
```

**Test email:**
```bash
python3 agents/email_sender.py --test
```

---

## 📊 Vendors Tracked

### **Hyperscalers** (Enterprise AI Platforms)
- **Google Vertex AI** - MLOps, Gemini, Model Garden
- **AWS Bedrock** - Foundation models, SageMaker
- **Azure AI Studio** - Azure OpenAI, Copilot Studio

### **AI-Native** (Model Providers)
- **OpenAI** - GPT-4/5, ChatGPT, DALL-E
- **Anthropic** - Claude Opus/Sonnet/Haiku
- **Cohere** - Command, Embed, Rerank

### **Startups** (Tooling & Infrastructure)
- **LangChain** - Agentic frameworks, LangGraph
- **Weights & Biases** - MLOps, experiment tracking
- **Hugging Face** - Open models, inference endpoints

**Customize:** Edit `config/vendors.yaml` to add/remove vendors

---

## 💰 Cost Estimate

**Using Vertex AI Claude Sonnet 4.6:**

| Component | Cost/Week | Cost/Year |
|-----------|-----------|-----------|
| Vertex AI (with caching) | $3-7 | $156-364 |
| NewsAPI (free tier) | $0 | $0 |
| GitHub API (public) | $0 | $0 |
| Gmail SMTP | $0 | $0 |
| **TOTAL** | **$3-7** | **$156-364** |

**Breakdown:**
- First run: ~$5-10 (creates prompt cache)
- Weekly runs: ~$1-3 (80% cache hit rate)
- Monthly: ~$12-30

**Compared to:**
- Manual research: ~5 hours/week × $100/hr = $26,000/year
- Analyst subscriptions: $10,000-50,000/year

---

## 🤖 Agent Architecture

### **1. News Collector Agent**
**File:** `agents/collector_news.py`

**What it does:**
- Queries NewsAPI for cloud AI keywords
- Categorizes articles by vendor
- Identifies signal types (launch, funding, partnership)
- Saves to `data/raw/YYYY-MM-DD/news_articles.json`

**Run manually:**
```bash
python3 agents/collector_news.py --days 7
```

**With NewsAPI key (optional):**
```bash
export NEWSAPI_KEY='your-key-from-newsapi.org'
python3 agents/collector_news.py --days 7
```

### **2. Analysis Agent (Vertex AI)**
**File:** `agents/analyzer_vertexai.py`

**What it does:**
- Loads articles from `data/raw/`
- Analyzes each with Claude Sonnet 4.6 via Vertex AI
- Uses prompt caching for vendor context (80% cost savings)
- Generates strategic insights, competitive analysis, LinkedIn hooks
- Saves to `data/processed/YYYY-MM-DD/analysis_results.json`

**Run manually:**
```bash
# Analyze all articles
python3 agents/analyzer_vertexai.py

# Analyze first 5 (for testing)
python3 agents/analyzer_vertexai.py --limit 5
```

**Output example:**
```json
{
  "type": "product_launch",
  "significance": "major",
  "market_impact": "enterprise_adoption",
  "strategic_analysis": "Google's Vertex AI Agent Builder signals...",
  "competitive_implications": "This moves Google closer to AWS Bedrock...",
  "linkedin_insight": "Is Google's Vertex AI bet on MLOps over models paying off?"
}
```

### **3. Email Delivery Agent**
**File:** `agents/email_sender.py`

**What it does:**
- Loads your SMTP configuration
- Attaches PDF report
- Sends to `your-email@example.com`
- Includes top 3 insights in email body

**Test email:**
```bash
python3 agents/email_sender.py --test
```

---

## 🧪 Testing

### **Test 1: Environment**
```bash
python3 test_setup.py
```

Checks:
- ✅ Vertex AI project ID
- ✅ Email configuration
- ✅ Python dependencies

### **Test 2: Vertex AI Connection**
```bash
python3 -c "
from anthropic import AnthropicVertex
import os

client = AnthropicVertex(
    region='us-east5',
    project_id=os.getenv('ANTHROPIC_VERTEX_PROJECT_ID')
)

response = client.messages.create(
    model='claude-sonnet-4-6@20250514',
    max_tokens=50,
    messages=[{'role': 'user', 'content': 'Hello!'}]
)

print(response.content[0].text)
"
```

Expected: `Hello! How can I assist you today?`

### **Test 3: Full Pipeline (Mock Mode)**
```bash
# 1. Collect mock data
python3 agents/collector_news.py

# 2. Analyze with Vertex AI
python3 agents/analyzer_vertexai.py --limit 3

# 3. Check results
cat data/processed/$(date +%Y-%m-%d)/analysis_results.json
```

---

## 🔐 Security Notes

### **Files NEVER to Commit**
(Already in `.gitignore`)

- `.env` - Vertex AI project ID
- `.env_email` - SMTP password
- `config/email_config.json` - Email addresses
- `data/raw/*` - Collected data
- `data/processed/*` - Analysis results
- `outputs/*` - Generated PDFs

### **What's Safe to Commit**
- Code in `agents/`
- Configuration templates
- Documentation
- Requirements

---

## 📖 Usage Examples

### **Weekly Manual Run**

```bash
# 1. Collect news
python3 agents/collector_news.py --days 7

# 2. Analyze
python3 agents/analyzer_vertexai.py

# 3. (TODO: Build presentation)
# python3 agents/content_builder.py

# 4. (TODO: Generate PDF)
# python3 generate_presentation_pdf.py

# 5. (TODO: Send email)
# python3 agents/email_sender.py --pdf outputs/report.pdf --week 2026-05-10
```

### **Analyze Specific Vendor**

```bash
# Collect all news
python3 agents/collector_news.py

# Filter for Google Vertex AI articles only
python3 -c "
import json
with open('data/raw/2026-05-10/news_articles.json') as f:
    data = json.load(f)
    vertex_articles = [a for a in data['articles'] if a['vendor'] == 'google_vertex_ai']
    print(f'Found {len(vertex_articles)} Vertex AI articles')
"

# Analyze them
python3 agents/analyzer_vertexai.py
```

---

## 🚧 Next Steps (TODO)

The following agents still need to be built:

### **Priority 1: Complete Core Pipeline**
- [ ] **Content Builder Agent** (`agents/content_builder.py`)
  - Converts analysis into presentation outline
  - 12-15 slide structure
  - Executive summary, deep dives, insights
  
- [ ] **PDF Generator** (`generate_presentation_pdf.py`)
  - Uses python-pptx or reportlab
  - Professional design template
  - Charts and visualizations

- [ ] **Main Orchestrator** (`generate_weekly_report.py`)
  - Runs all agents in sequence
  - Error handling and logging
  - Weekly automation entry point

### **Priority 2: Additional Data Sources**
- [ ] **Web Scraper Agent** (`agents/collector_web.py`)
  - Scrapes vendor blogs, docs, pricing pages
  - Detects changes and announcements
  
- [ ] **GitHub Trends Agent** (`agents/collector_github.py`)
  - Tracks repo activity (stars, commits, releases)
  - Developer ecosystem signals

### **Priority 3: Automation**
- [ ] **Cron/Launchd Setup**
  - Friday 2 PM automation
  - Logging and error notifications

### **Priority 4: Enhancements**
- [ ] LinkedIn post draft generator
- [ ] Slack/Teams integration
- [ ] Historical trend analysis
- [ ] Custom vendor watchlists

---

## 🐛 Troubleshooting

### **Error: "Could not determine credentials"**
```bash
# Re-authenticate with gcloud
gcloud auth application-default login

# Verify
gcloud auth application-default print-access-token
```

### **Error: "ANTHROPIC_VERTEX_PROJECT_ID not set"**
```bash
# Check .env file
cat .env

# Should contain:
# export ANTHROPIC_VERTEX_PROJECT_ID=your-gcp-project-id

# Source it
source .env
echo $ANTHROPIC_VERTEX_PROJECT_ID
```

### **Error: "SMTP authentication failed"**
```bash
# Check .env_email
cat .env_email

# Verify SMTP_PASSWORD is set
# If not, get a Gmail App Password:
# https://myaccount.google.com/apppasswords

# Test email
python3 agents/email_sender.py --test
```

### **Error: "Permission denied on Vertex AI"**
```bash
# Grant yourself Vertex AI User role
gcloud projects add-iam-policy-binding your-gcp-project-id \
    --member="user:$(gcloud config get-value account)" \
    --role="roles/aiplatform.user"
```

---

## 📚 Resources

- **Vertex AI Docs:** https://cloud.google.com/vertex-ai/docs
- **Claude on Vertex AI:** https://cloud.google.com/vertex-ai/generative-ai/docs/partner-models/use-claude
- **Anthropic SDK:** https://github.com/anthropics/anthropic-sdk-python
- **NewsAPI:** https://newsapi.org/docs

---

## 🤝 Contributing

This is a personal project, but feedback and suggestions welcome!

**Contact:** your-email@example.com

---

## 📄 License

MIT License - See LICENSE file

---

**Built with:**
- Google Vertex AI (Claude Sonnet 4.6)
- Python 3.10+
- NewsAPI, GitHub API
- Gmail SMTP

**Maintained by:** Anand Reddy (Cloud AI Product Manager @ Red Hat)
