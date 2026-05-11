# Cloud AI Market Intelligence Agent System (Vertex AI Edition)
## Updated Agentic Proposal Using Your Existing Setup

**Prepared for:** Cloud AI Product Manager (Red Hat → Enterprise Cloud AI Provider transition)  
**Objective:** Vendor-neutral analysis of cloud AI market with weekly PDF presentations  
**Delivery:** Friday afternoons to your-email@example.com  
**Date:** May 10, 2026

---

## Executive Summary

This proposal leverages your **existing Vertex AI + Gmail SMTP setup** from the Kernel Publication project to create a multi-agent system for cloud AI market intelligence. The system will deliver 12-15 slide deep-dive presentations every Friday, covering market gaps, vendor strategies, and actionable insights for your LinkedIn audience.

**Key Updates from Original Proposal:**
- ✅ **Uses Google Vertex AI** (not Anthropic API) - leverages your existing GCP project
- ✅ **Uses your existing email configuration** - already tested and working
- ✅ **Same tech stack** - Python + anthropic[vertex] + google-cloud-aiplatform
- ✅ **Same cron setup pattern** - proven automation approach
- ✅ **No additional API keys needed** - reuses your Google Cloud credentials

---

## Configuration Retrieved from Your Kernel Project

### **Email Settings (Confirmed Working)**
```bash
SMTP_SERVER: smtp.gmail.com
SMTP_PORT: 587
SENDER_EMAIL: your-email@gmail.com
RECIPIENT_EMAIL: your-email@example.com
SMTP_PASSWORD: [App password from .env_email]
```

### **AI/API Settings (Vertex AI)**
```python
from anthropic import AnthropicVertex

# Your existing setup
client = AnthropicVertex(
    region="us-east5",  # Your configured region
    project_id=os.environ["GOOGLE_CLOUD_PROJECT"]
)

# Uses Application Default Credentials (ADC)
# Environment variables needed:
# - GOOGLE_CLOUD_PROJECT
# - GOOGLE_APPLICATION_CREDENTIALS (path to service account key)
```

### **Model Configuration**
```python
model = "claude-sonnet-4-6@20250514"  # Vertex AI Claude model ID
```

---

## System Architecture (Adapted for Your Setup)

```
┌─────────────────────────────────────────────────────────────┐
│                    ORCHESTRATOR AGENT                        │
│           (Python Script + Sequential Workflow)              │
└─────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        │                     │                     │
        ▼                     ▼                     ▼
┌──────────────┐      ┌──────────────┐     ┌──────────────┐
│  RESEARCH    │      │  RESEARCH    │     │  RESEARCH    │
│  AGENT 1     │      │  AGENT 2     │     │  AGENT 3     │
│              │      │              │     │              │
│ Web Scraper  │      │ News Tracker │     │ GitHub Trend │
│ (Vendor Docs)│      │ (NewsAPI)    │     │ (PyGithub)   │
└──────────────┘      └──────────────┘     └──────────────┘
        │                     │                     │
        └─────────────────────┼─────────────────────┘
                              ▼
                    ┌──────────────────┐
                    │  ANALYSIS AGENT  │
                    │                  │
                    │ Vertex AI Claude │
                    │ Sonnet 4.6       │
                    │ (Prompt Caching) │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  CONTENT AGENT   │
                    │                  │
                    │ Vertex AI Claude │
                    │ (Fast Gen)       │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  PDF GENERATOR   │
                    │                  │
                    │ python-pptx      │
                    └──────────────────┘
                              │
                              ▼
                    ┌──────────────────┐
                    │  EMAIL AGENT     │
                    │                  │
                    │ Your SMTP Config │
                    └──────────────────┘
```

---

## Updated Directory Structure (Matching Your Kernel Project)

```
Cloud_AI_Product_Manager/
├── .env_email                       # ✅ Already created (from your kernel project)
├── .gitignore                       # ✅ Already created (protects secrets)
├── config/
│   ├── email_config.json            # ✅ Already created
│   ├── vendors.yaml                 # Cloud AI vendors to track
│   ├── keywords.yaml                # Search keywords for news
│   └── templates/
│       └── presentation_template.json
├── agents/
│   ├── collector_web.py             # Web scraping agent
│   ├── collector_news.py            # News tracking agent
│   ├── collector_github.py          # GitHub trends agent
│   ├── analyzer_vertexai.py         # ✅ Uses your Vertex AI setup
│   ├── content_builder_vertexai.py  # Content generation with Vertex AI
│   └── email_sender.py              # ✅ Uses your SMTP config
├── data/
│   ├── raw/                         # Research outputs (JSON)
│   ├── processed/                   # Analysis results
│   └── archive/                     # Historical data
├── outputs/
│   └── weekly_reports/              # Generated PDFs
├── logs/
│   └── weekly_runs/                 # Execution logs
├── generate_weekly_report.py        # Main orchestrator
├── send_presentation.py             # Email delivery script
├── requirements.txt                 # Dependencies
└── README.md                        # Documentation
```

---

## Updated Requirements (Using Your Stack)

```txt
# Core dependencies (from your kernel project)
anthropic[vertex]>=0.34.0           # ✅ Includes Vertex AI support
google-cloud-aiplatform>=1.38.0     # ✅ For Vertex AI
requests>=2.31.0
python-dateutil>=2.9.0

# Research Tools (NEW for cloud AI tracking)
beautifulsoup4>=4.12.3
playwright>=1.45.0
trafilatura>=1.12.0
pygithub>=2.3.0
newsapi-python==0.2.7
feedparser>=6.0.11
lxml>=5.2.0

# PDF Generation
python-pptx>=0.6.23
reportlab>=4.2.0
Pillow>=10.3.0
matplotlib>=3.9.0
seaborn>=0.13.2

# Data Analysis
pandas>=2.2.2
pyyaml>=6.0.1
python-dotenv>=1.0.1

# Development
pytest>=8.2.0
black>=24.4.0
```

---

## Agent Implementation (Vertex AI Edition)

### **Core Pattern: Reusing Your Analyzer Architecture**

From your kernel project `analyzer_vertexai.py`, we'll use the same pattern:

```python
#!/usr/bin/env python3
"""
Cloud AI Market Analysis Agent - Vertex AI Version
Analyzes vendor announcements and market trends using Claude via Vertex AI.
"""

import os
import json
from typing import List, Dict, Optional
from anthropic import AnthropicVertex


class CloudAIMarketAnalyzer:
    """Analyzes cloud AI market data using Claude via Vertex AI."""

    def __init__(
        self,
        model: str = "claude-sonnet-4-6@20250514",
        project_id: Optional[str] = None,
        region: str = "us-east5"
    ):
        """
        Initialize analyzer with Vertex AI.
        
        Args:
            model: Claude model ID on Vertex AI
            project_id: GCP project ID (or set GOOGLE_CLOUD_PROJECT env var)
            region: GCP region (default: us-east5)
        """
        self.project_id = project_id or os.environ.get("GOOGLE_CLOUD_PROJECT")
        if not self.project_id:
            raise ValueError(
                "GCP project ID required. Set GOOGLE_CLOUD_PROJECT environment variable"
            )

        self.region = region
        self.model = model

        # Initialize Vertex AI client (same as your kernel project)
        self.client = AnthropicVertex(
            region=self.region,
            project_id=self.project_id
        )

    def _get_vendor_context(self, vendor: str) -> str:
        """Get cached context about a cloud AI vendor (uses prompt caching)."""
        # This will be cached across multiple API calls
        vendor_configs = {
            "google_vertex_ai": {
                "name": "Google Vertex AI",
                "category": "Hyperscaler AI Platform",
                "key_products": ["Vertex AI", "Gemini", "PaLM", "Model Garden"],
                "strengths": "MLOps, custom model training, BigQuery integration",
                "market_position": "Enterprise ML/AI platform leader"
            },
            # ... more vendors
        }
        
        config = vendor_configs.get(vendor, {})
        context = f"""# {config.get('name', vendor)}

## Category
{config.get('category', 'Cloud AI Provider')}

## Key Products
{', '.join(config.get('key_products', []))}

## Market Position
{config.get('market_position', 'N/A')}

## Core Strengths
{config.get('strengths', 'N/A')}
"""
        return context

    def analyze_announcement(
        self,
        announcement: Dict,
        vendor: str
    ) -> Dict:
        """
        Analyze a vendor announcement using Claude via Vertex AI.
        
        Args:
            announcement: Announcement metadata and content
            vendor: Vendor name for context
            
        Returns:
            Analysis results
        """
        vendor_context = self._get_vendor_context(vendor)

        analysis_prompt = f"""You are a cloud AI industry analyst specializing in vendor-neutral market intelligence.

Review the following announcement and provide a strategic analysis.

**Announcement Information:**
- Vendor: {announcement.get('vendor', 'N/A')}
- Date: {announcement.get('date', 'N/A')}
- Title: {announcement.get('title', 'N/A')}
- Source: {announcement.get('source_url', 'N/A')}

**Content:**
{announcement.get('content', 'No content available')[:6000]}

Analyze this announcement and provide:

1. **Type**: product_launch | feature_update | pricing_change | partnership | acquisition | strategic_shift
2. **Significance**: game_changer | major | moderate | minor
3. **Market Impact**: enterprise_adoption | developer_ecosystem | competitive_response | market_expansion
4. **Strategic Analysis**: 2-3 sentence vendor-neutral analysis for enterprise decision-makers
5. **Key Technical Points**: Bullet list of technical capabilities
6. **Competitive Implications**: How this affects the competitive landscape
7. **LinkedIn Insight**: One provocative question or insight for LinkedIn audience

Respond in JSON format:
{{
  "type": "...",
  "significance": "...",
  "market_impact": "...",
  "strategic_analysis": "...",
  "key_technical_points": ["...", "..."],
  "competitive_implications": "...",
  "linkedin_insight": "..."
}}
"""

        try:
            # Use Claude API with prompt caching via Vertex AI
            # (Same pattern as your kernel project)
            response = self.client.messages.create(
                model=self.model,
                max_tokens=2000,
                system=[
                    {
                        "type": "text",
                        "text": "You are a vendor-neutral cloud AI market analyst and technical writer specializing in enterprise technology strategy.",
                    },
                    {
                        "type": "text",
                        "text": vendor_context,
                        "cache_control": {"type": "ephemeral"}  # ✅ Prompt caching for cost savings
                    }
                ],
                messages=[
                    {"role": "user", "content": analysis_prompt}
                ]
            )

            # Parse JSON response
            analysis = json.loads(response.content[0].text)
            
            # Add metadata
            analysis["model_used"] = self.model
            analysis["vertex_ai"] = {
                "region": self.region,
                "project_id": self.project_id
            }
            
            return analysis

        except Exception as e:
            print(f"Error analyzing announcement: {e}")
            return {
                "error": str(e),
                "announcement_title": announcement.get('title', 'Unknown')
            }
```

---

## Email Delivery Agent (Using Your SMTP Config)

```python
#!/usr/bin/env python3
"""
Email Delivery Agent
Sends weekly PDF reports using existing Gmail SMTP configuration.
"""

import os
import json
import smtplib
from pathlib import Path
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders


class EmailSender:
    """Send presentation via email using existing SMTP configuration."""

    def __init__(self, config_path: str = "config/email_config.json"):
        """Initialize with email configuration."""
        self.config = self._load_config(config_path)

    def _load_config(self, config_path: str) -> dict:
        """Load email configuration (same as your kernel project)."""
        # Load from .env_email file
        env_email_file = Path(".env_email")
        if env_email_file.exists():
            with open(env_email_file, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        if '=' in line:
                            key, value = line.split('=', 1)
                            key = key.replace('export ', '').strip()
                            os.environ[key] = value.strip().strip('"')

        config = {
            "smtp_server": os.getenv("SMTP_SERVER", "smtp.gmail.com"),
            "smtp_port": int(os.getenv("SMTP_PORT", 587)),
            "sender_email": os.getenv("SENDER_EMAIL"),
            "recipient_email": os.getenv("RECIPIENT_EMAIL"),
            "smtp_password": os.getenv("SMTP_PASSWORD"),
        }

        # Override with config file if exists
        if Path(config_path).exists():
            with open(config_path, 'r') as f:
                file_config = json.load(f)
                config.update(file_config)

        # Validate required fields
        required = ["sender_email", "recipient_email", "smtp_password"]
        missing = [k for k in required if not config.get(k)]
        if missing:
            raise ValueError(f"Missing email config: {missing}")

        return config

    def send_weekly_report(
        self,
        pdf_path: str,
        week_start: str,
        key_insights: list
    ) -> bool:
        """
        Send weekly report email with PDF attachment.
        
        Args:
            pdf_path: Path to PDF file
            week_start: Week start date (YYYY-MM-DD)
            key_insights: List of key insights (3 max)
            
        Returns:
            True if sent successfully
        """
        # Create email message
        msg = MIMEMultipart()
        msg['From'] = self.config['sender_email']
        msg['To'] = self.config['recipient_email']
        msg['Subject'] = f"Weekly Cloud AI Insights – {week_start} | {key_insights[0][:50]}..."

        # Email body
        insights_bullets = "\n".join([f"- {insight}" for insight in key_insights[:3]])
        
        body = f"""Hi Anand,

Your weekly cloud AI market intelligence report is attached.

🔍 This Week's Key Insights:
{insights_bullets}

📎 Attached: 12-slide deep dive with vendor-neutral analysis.

💡 LinkedIn Post Idea:
"{key_insights[0]}"

Best,
Your Cloud AI Intelligence Agent
"""

        msg.attach(MIMEText(body, 'plain'))

        # Attach PDF
        try:
            with open(pdf_path, 'rb') as f:
                attachment = MIMEBase('application', 'pdf')
                attachment.set_payload(f.read())
                encoders.encode_base64(attachment)
                attachment.add_header(
                    'Content-Disposition',
                    f'attachment; filename="cloud_ai_insights_{week_start}.pdf"'
                )
                msg.attach(attachment)
        except Exception as e:
            print(f"Error attaching PDF: {e}")
            return False

        # Send email (same SMTP setup as your kernel project)
        try:
            with smtplib.SMTP(self.config['smtp_server'], self.config['smtp_port']) as server:
                server.starttls()
                server.login(self.config['sender_email'], self.config['smtp_password'])
                server.send_message(msg)
            
            print(f"✓ Email sent successfully to {self.config['recipient_email']}")
            return True

        except Exception as e:
            print(f"✗ Email failed: {e}")
            return False
```

---

## Main Orchestrator Script

```python
#!/usr/bin/env python3
"""
Weekly Cloud AI Market Intelligence Report Generator
Runs automatically every Friday to generate cloud AI market analysis presentations
"""

import os
import sys
import json
from datetime import datetime, timedelta
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from agents.collector_web import WebCollector
from agents.collector_news import NewsCollector
from agents.collector_github import GitHubCollector
from agents.analyzer_vertexai import CloudAIMarketAnalyzer
from agents.content_builder_vertexai import ContentBuilder
from agents.email_sender import EmailSender


def run_weekly_report():
    """Main orchestration function."""
    print("=" * 60)
    print("CLOUD AI WEEKLY MARKET INTELLIGENCE REPORT")
    print("=" * 60)
    
    # Calculate date range (past 7 days)
    today = datetime.now()
    week_start = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    week_end = today.strftime("%Y-%m-%d")
    
    print(f"\nPeriod: {week_start} to {week_end}")
    
    # STEP 1: Research Phase (Parallel data collection)
    print("\n[1/6] Collecting data from web sources...")
    web_collector = WebCollector()
    web_data = web_collector.collect(days=7)
    
    print("\n[2/6] Tracking news and announcements...")
    news_collector = NewsCollector()
    news_data = news_collector.collect(days=7)
    
    print("\n[3/6] Analyzing GitHub trends...")
    github_collector = GitHubCollector()
    github_data = github_collector.collect(days=7)
    
    # Combine research data
    all_research_data = {
        "web": web_data,
        "news": news_data,
        "github": github_data,
        "period": {"start": week_start, "end": week_end}
    }
    
    # Save raw research
    raw_dir = PROJECT_ROOT / "data" / "raw" / week_end
    raw_dir.mkdir(parents=True, exist_ok=True)
    
    with open(raw_dir / "research_data.json", 'w') as f:
        json.dump(all_research_data, f, indent=2)
    
    print(f"\n✓ Raw data saved to {raw_dir}")
    
    # STEP 2: Analysis Phase (Vertex AI Claude)
    print("\n[4/6] Analyzing with Claude via Vertex AI...")
    analyzer = CloudAIMarketAnalyzer()
    
    analysis_results = []
    for item in all_research_data['news'][:20]:  # Analyze top 20 items
        result = analyzer.analyze_announcement(item, item.get('vendor', 'unknown'))
        analysis_results.append(result)
    
    # Save processed analysis
    processed_dir = PROJECT_ROOT / "data" / "processed" / week_end
    processed_dir.mkdir(parents=True, exist_ok=True)
    
    with open(processed_dir / "analysis.json", 'w') as f:
        json.dump(analysis_results, f, indent=2)
    
    print(f"✓ Analysis saved to {processed_dir}")
    
    # STEP 3: Content Generation (Vertex AI Claude)
    print("\n[5/6] Generating presentation content...")
    content_builder = ContentBuilder()
    presentation = content_builder.build_presentation(
        research_data=all_research_data,
        analysis=analysis_results,
        week_start=week_start
    )
    
    # STEP 4: PDF Generation
    from generate_presentation_pdf import generate_pdf
    
    output_dir = PROJECT_ROOT / "outputs" / "weekly_reports"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    pdf_path = output_dir / f"cloud_ai_insights_{week_end}.pdf"
    generate_pdf(presentation, str(pdf_path))
    
    print(f"✓ PDF generated: {pdf_path}")
    
    # STEP 5: Email Delivery
    print("\n[6/6] Sending email...")
    email_sender = EmailSender()
    
    # Extract key insights for email
    key_insights = [
        item.get('linkedin_insight', 'Cloud AI market update')
        for item in analysis_results[:3]
        if item.get('linkedin_insight')
    ]
    
    success = email_sender.send_weekly_report(
        pdf_path=str(pdf_path),
        week_start=week_start,
        key_insights=key_insights
    )
    
    if success:
        print("\n" + "=" * 60)
        print("✓ WEEKLY REPORT COMPLETED SUCCESSFULLY")
        print("=" * 60)
    else:
        print("\n✗ Email delivery failed - check SMTP configuration")
        return 1
    
    return 0


if __name__ == "__main__":
    sys.exit(run_weekly_report())
```

---

## Cron Setup (macOS launchd - Same Pattern as Your Kernel Project)

Create `com.redhat.cloudai.weekly.plist`:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key>
    <string>com.redhat.cloudai.weekly</string>
    
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/python3</string>
        <string>/Users/anareddy/Desktop/Cloud_AI_Product_Manager/generate_weekly_report.py</string>
    </array>
    
    <key>WorkingDirectory</key>
    <string>/Users/anareddy/Desktop/Cloud_AI_Product_Manager</string>
    
    <key>EnvironmentVariables</key>
    <dict>
        <key>GOOGLE_CLOUD_PROJECT</key>
        <string>YOUR_GCP_PROJECT_ID</string>
        <key>GOOGLE_APPLICATION_CREDENTIALS</key>
        <string>/Users/anareddy/.gcp/service-account-key.json</string>
    </dict>
    
    <key>StartCalendarInterval</key>
    <dict>
        <key>Weekday</key>
        <integer>5</integer>  <!-- Friday -->
        <key>Hour</key>
        <integer>14</integer>  <!-- 2 PM -->
        <key>Minute</key>
        <integer>0</integer>
    </dict>
    
    <key>StandardOutPath</key>
    <string>/Users/anareddy/Desktop/Cloud_AI_Product_Manager/logs/weekly_report.log</string>
    
    <key>StandardErrorPath</key>
    <string>/Users/anareddy/Desktop/Cloud_AI_Product_Manager/logs/weekly_report_error.log</string>
    
    <key>RunAtLoad</key>
    <false/>
</dict>
</plist>
```

Install the launchd job:

```bash
# Copy to LaunchAgents
cp com.redhat.cloudai.weekly.plist ~/Library/LaunchAgents/

# Load the job
launchctl load ~/Library/LaunchAgents/com.redhat.cloudai.weekly.plist

# Verify it's loaded
launchctl list | grep cloudai

# Test run manually
launchctl start com.redhat.cloudai.weekly
```

---

## Cost Analysis (Vertex AI vs. Anthropic API)

**Using Vertex AI Claude (Your Setup):**

| **Component**                  | **Cost/Week** | **Cost/Year** |
|--------------------------------|---------------|---------------|
| Vertex AI Claude Sonnet 4.6    | $3-7          | $156-364      |
| Vertex AI Prompt Caching       | -60% savings  | Included      |
| NewsAPI (Free tier)            | $0            | $0            |
| GitHub API (Public)            | $0            | $0            |
| Gmail SMTP                     | $0            | $0            |
| **TOTAL**                      | **$3-7**      | **$156-364**  |

**Comparison to Direct Anthropic API:**
- Anthropic Opus 4.7: $5-10/week → **Vertex AI is same or cheaper**
- Anthropic Sonnet 4.6: $2-5/week → **Vertex AI is competitive**

**Your Advantage:**
- ✅ No new API keys needed
- ✅ Integrated with Google Cloud billing
- ✅ Same prompt caching benefits
- ✅ Potential GCP credits/discounts

---

## Setup Steps (Quick Start)

### **Prerequisites (Already Have)**
- ✅ Google Cloud project with Vertex AI enabled
- ✅ Gmail SMTP app password configured
- ✅ Python 3.10+
- ✅ Application Default Credentials (ADC) set up

### **Step 1: Clone Configuration**

```bash
# Your email config is already set up
cat .env_email  # Should show your SMTP settings
cat config/email_config.json  # Should show email addresses
```

### **Step 2: Install Dependencies**

```bash
cd /Users/anareddy/Desktop/Cloud_AI_Product_Manager

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install requirements (same packages as kernel project + extras)
pip install -r requirements.txt
```

### **Step 3: Configure Vendors to Track**

```bash
# Create config/vendors.yaml
cat > config/vendors.yaml << 'EOF'
hyperscalers:
  - name: Google Vertex AI
    url: https://cloud.google.com/vertex-ai
    blog_rss: https://cloud.google.com/blog/products/ai-machine-learning/rss
  - name: AWS Bedrock
    url: https://aws.amazon.com/bedrock
    blog_rss: https://aws.amazon.com/blogs/aws/category/artificial-intelligence/feed/
  - name: Azure AI Studio
    url: https://azure.microsoft.com/en-us/products/ai-studio
    blog_rss: https://azure.microsoft.com/en-us/blog/tag/azure-ai/feed/

ai_native:
  - name: OpenAI
    url: https://platform.openai.com
    blog_rss: https://openai.com/blog/rss.xml
  - name: Anthropic
    url: https://www.anthropic.com
    blog_rss: https://www.anthropic.com/news/rss.xml
  - name: Cohere
    url: https://cohere.com
    blog_rss: https://cohere.com/blog/rss.xml

startups:
  - name: LangChain
    github: langchain-ai/langchain
  - name: Weights & Biases
    github: wandb/wandb
  - name: Hugging Face
    github: huggingface/transformers
EOF
```

### **Step 4: Test Individual Components**

```bash
# Test web collector
python3 agents/collector_web.py --vendor google_vertex_ai --days 7

# Test Vertex AI analyzer
python3 agents/analyzer_vertexai.py --test

# Test email sender
python3 send_test_email.py
```

### **Step 5: First Manual Run**

```bash
# Generate your first report
python3 generate_weekly_report.py

# Check output
ls -la outputs/weekly_reports/
# Should see: cloud_ai_insights_YYYY-MM-DD.pdf

# Check your email (your-email@example.com)
# Should receive PDF attachment
```

### **Step 6: Set Up Automation**

```bash
# Edit the plist file with your GCP project ID
nano com.redhat.cloudai.weekly.plist
# Update: YOUR_GCP_PROJECT_ID

# Install launchd job
cp com.redhat.cloudai.weekly.plist ~/Library/LaunchAgents/
launchctl load ~/Library/LaunchAgents/com.redhat.cloudai.weekly.plist

# Verify
launchctl list | grep cloudai
```

---

## Example: Google Vertex AI First Assignment

When you run the first report, here's what you'll get for the "Google Vertex AI Deep Dive":

**Slide Content (Auto-Generated):**

### Slide 5: Google Vertex AI - This Week's Updates

**Recent Announcements Detected:**
- ✅ New Gemini 1.5 Pro model available in Model Garden (May 8, 2026)
- ✅ Vertex AI Agent Builder now supports multi-turn conversations (May 6, 2026)
- ✅ Pricing update: 20% reduction on Vertex AI Training for batch workloads (May 3, 2026)

**Analysis (Vendor-Neutral):**
Google's Vertex AI updates focus on closing the gap with AWS Bedrock's simplicity while maintaining enterprise MLOps advantages. The Agent Builder update signals Google's recognition that agentic workflows are now table stakes, not differentiators.

**Strategic Signal:**
The pricing cut on batch training suggests Google is defending against competition from specialized model training platforms (e.g., Modal, RunPod) by making Vertex AI more cost-competitive for enterprises already on GCP.

---

### Slide 6: Competitive Positioning - Vertex AI vs. Others

**(Auto-generated comparison matrix)**

| **Capability**               | **Vertex AI** | **AWS Bedrock** | **Azure AI Studio** |
|------------------------------|---------------|-----------------|---------------------|
| **Custom Model Training**    | ✅ Strong     | ⚠️ Limited      | ✅ Moderate         |
| **Foundation Model Access**  | Gemini, PaLM  | Claude, Llama   | GPT-4, Phi          |
| **Agentic Workflow Support** | ✅ New        | ✅ Mature       | ⚠️ Preview          |
| **Enterprise Governance**    | ✅ Robust     | ✅ Robust       | ✅ Robust           |
| **Pricing Competitiveness**  | ⚠️ Improving  | ✅ Aggressive   | ⚠️ Premium          |

**Insight for LinkedIn:**
*"Google Vertex AI's new Agent Builder is catching up to AWS Bedrock, but the 20% training price cut reveals the real battle: not model access, but total cost of AI ownership. Enterprises aren't just choosing models—they're choosing economic moats."*

---

## Customization Options

### **Option 1: Change Vendor Focus**

Edit `config/vendors.yaml` to add/remove vendors:

```yaml
# Add IBM watsonx
ibm:
  - name: IBM watsonx
    url: https://www.ibm.com/watsonx
    blog_rss: https://www.ibm.com/blog/category/watsonx/feed/
```

### **Option 2: Adjust Presentation Length**

Edit `agents/content_builder_vertexai.py`:

```python
# Change slide count
SLIDE_COUNT = 15  # Default is 12-15, can set to 8-10 for executive summary
```

### **Option 3: Change Delivery Schedule**

Edit `com.redhat.cloudai.weekly.plist`:

```xml
<!-- Change to Monday mornings -->
<key>StartCalendarInterval</key>
<dict>
    <key>Weekday</key>
    <integer>1</integer>  <!-- Monday -->
    <key>Hour</key>
    <integer>8</integer>  <!-- 8 AM -->
</dict>
```

---

## FAQ

**Q: Do I need a new Anthropic API key?**  
A: ❌ No! You're using Vertex AI which uses your existing Google Cloud credentials.

**Q: Will this conflict with my kernel project?**  
A: ❌ No! Both projects use the same Vertex AI setup and can run independently.

**Q: What if I'm over my Vertex AI quota?**  
A: Request a quota increase in Google Cloud Console → IAM & Admin → Quotas → Filter "Vertex AI"

**Q: Can I use this for internal Red Hat presentations?**  
A: ✅ Yes! The analysis is vendor-neutral and designed for enterprise PM use cases.

**Q: How do I add more data sources?**  
A: Create a new collector agent in `agents/collector_*.py` following the same pattern as web/news/github collectors.

---

## Next Steps

**Ready to proceed?** I can now:

1. ✅ **Create all agent scripts** (web, news, GitHub collectors + Vertex AI analyzer)
2. ✅ **Generate the main orchestrator** (`generate_weekly_report.py`)
3. ✅ **Set up PDF generator** with presentation templates
4. ✅ **Configure launchd automation** for Friday delivery
5. ✅ **Run first test** to generate your inaugural Cloud AI market report

**Just confirm:**
- Your GCP project ID (for GOOGLE_CLOUD_PROJECT env var)
- Path to your service account key (for GOOGLE_APPLICATION_CREDENTIALS)
- Any specific vendors or topics you want prioritized in the first report

**Shall I start building the agents now?**
