#!/usr/bin/env python3
"""
Weekly Cloud AI Market Intelligence Report (Mock Version)
Runs with mock data and mock AI - perfect for testing and Friday automation.
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


def load_environment():
    """Load environment variables."""
    env_file = Path(".env")
    if env_file.exists():
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.replace('export ', '').strip()
                    value = value.strip().strip('"').strip("'")
                    os.environ[key] = value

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


def collect_mock_news(days=7):
    """Create mock news articles for testing."""
    from agents.collector_news import NewsCollector

    print(f"\n{'='*70}")
    print(f"STEP 1: COLLECTING NEWS (MOCK MODE)")
    print(f"{'='*70}")

    collector = NewsCollector()
    articles = collector._get_mock_data(days)

    print(f"✓ Using {len(articles)} mock articles for demo")
    return articles


def analyze_articles(articles):
    """Analyze articles with Mock AI."""
    from agents.analyzer_mock import CloudAIMarketAnalyzerMock

    print(f"\n{'='*70}")
    print(f"STEP 2: ANALYZING WITH MOCK AI")
    print(f"{'='*70}")

    analyzer = CloudAIMarketAnalyzerMock()
    results = analyzer.analyze_batch(articles)

    return results


def generate_text_report(results, week_start, week_end):
    """Generate text summary report."""
    today = datetime.now().strftime("%Y-%m-%d")
    output_dir = Path("outputs/weekly_reports")
    output_dir.mkdir(parents=True, exist_ok=True)

    report_file = output_dir / f"report_{today}.txt"

    # Extract insights
    insights = []
    for result in results:
        if 'error' not in result:
            insight = result.get('linkedin_insight', '')
            if insight:
                insights.append(insight)

    # Group by vendor
    by_vendor = {}
    for result in results:
        if 'error' not in result:
            vendor = result.get('vendor', 'unknown')
            if vendor not in by_vendor:
                by_vendor[vendor] = []
            by_vendor[vendor].append(result)

    # Write report
    with open(report_file, 'w') as f:
        f.write("="*70 + "\n")
        f.write("WEEKLY CLOUD AI MARKET INTELLIGENCE REPORT\n")
        f.write("="*70 + "\n")
        f.write(f"\nWeek: {week_start} to {week_end}\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Articles Analyzed: {len(results)}\n")
        f.write(f"Mode: Mock/Simulation (for testing)\n")

        f.write(f"\n{'='*70}\n")
        f.write("KEY INSIGHTS FOR LINKEDIN\n")
        f.write("="*70 + "\n\n")

        for i, insight in enumerate(insights[:5], 1):
            f.write(f"{i}. {insight}\n\n")

        f.write(f"\n{'='*70}\n")
        f.write("VENDOR ANALYSIS\n")
        f.write("="*70 + "\n\n")

        for vendor, analyses in sorted(by_vendor.items()):
            f.write(f"{vendor.replace('_', ' ').title()}:\n")
            for analysis in analyses[:1]:  # First article per vendor
                f.write(f"  • {analysis.get('article_title', 'N/A')}\n")
                f.write(f"    Type: {analysis.get('type', 'N/A')}\n")
                f.write(f"    Significance: {analysis.get('significance', 'N/A')}\n")
                f.write(f"    Analysis: {analysis.get('strategic_analysis', 'N/A')}\n\n")
                f.write(f"    Competitive: {analysis.get('competitive_implications', 'N/A')}\n\n")

        f.write(f"\n{'='*70}\n")
        f.write("DECISION FRAMEWORK\n")
        f.write("="*70 + "\n\n")

        f.write("""Choose GOOGLE VERTEX AI if:
  ✓ Already on GCP (cost optimization)
  ✓ Need custom model training (not just inference)
  ✓ Require strong MLOps and data governance
  ✓ Have data science teams building proprietary models

Choose AWS BEDROCK if:
  ✓ Want maximum model variety and choice
  ✓ Need fastest time to production with pre-trained models
  ✓ Already on AWS (infrastructure alignment)
  ✓ Prefer serverless, consumption-based approach

Choose AZURE AI STUDIO if:
  ✓ Microsoft 365/Dynamics shop
  ✓ Need low-code AI development (Copilot Studio)
  ✓ Tight integration with productivity tools required

Choose OPENAI DIRECT if:
  ✓ Need cutting-edge GPT models first
  ✓ Cloud-agnostic strategy
  ✓ Budget for dedicated capacity ($2M+)

Choose ANTHROPIC (MULTI-CLOUD) if:
  ✓ Prefer multi-cloud flexibility
  ✓ Constitutional AI alignment matters
  ✓ Want to avoid single cloud vendor lock-in

""")

        f.write(f"\n{'='*70}\n")
        f.write("NEXT WEEK'S WATCH LIST\n")
        f.write("="*70 + "\n\n")

        f.write("Monitor these areas:\n")
        f.write("  • Google I/O announcements (Gemini updates)\n")
        f.write("  • AWS re:Invent (Bedrock expansions)\n")
        f.write("  • Microsoft Build (Azure AI Studio features)\n")
        f.write("  • OpenAI product launches\n")
        f.write("  • AI startup funding rounds\n\n")

    print(f"✓ Text report saved: {report_file}")
    return report_file, insights


def send_email_report(report_file, insights, week_start):
    """Send email with report."""
    from agents.email_sender import EmailSender

    print(f"\n{'='*70}")
    print(f"STEP 3: SENDING EMAIL")
    print(f"{'='*70}")

    try:
        sender = EmailSender()

        # Create email
        import smtplib
        from email.mime.multipart import MIMEMultipart
        from email.mime.text import MIMEText

        msg = MIMEMultipart()
        msg['From'] = sender.config['sender_email']
        msg['To'] = sender.config['recipient_email']
        msg['Subject'] = f"Weekly Cloud AI Insights – {week_start} (Demo Mode)"

        # Read report
        with open(report_file) as f:
            body = f.read()

        msg.attach(MIMEText(body, 'plain'))

        # Send
        with smtplib.SMTP(sender.config['smtp_server'], sender.config['smtp_port']) as server:
            server.starttls()
            server.login(sender.config['sender_email'], sender.config['smtp_password'])
            server.send_message(msg)

        print(f"✓ Email sent to {sender.config['recipient_email']}")
        return True

    except Exception as e:
        print(f"⚠️  Email not configured or failed: {e}")
        print(f"   Report saved locally instead")
        return False


def main():
    """Run weekly report generation."""
    print(f"\n{'='*70}")
    print(f"WEEKLY CLOUD AI MARKET INTELLIGENCE REPORT (MOCK MODE)")
    print(f"{'='*70}")
    print(f"\n⚠️  Running in DEMO/TEST mode")
    print(f"   Using mock data and simulated AI analysis")
    print(f"   Perfect for testing the system before adding real AI\n")

    # Load environment
    load_environment()

    # Calculate date range
    today = datetime.now()
    week_start = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    week_end = today.strftime("%Y-%m-%d")

    print(f"Period: {week_start} to {week_end}")

    try:
        # Step 1: Collect mock news
        articles = collect_mock_news(days=7)

        # Step 2: Analyze with mock AI
        results = analyze_articles(articles)

        # Step 3: Generate report
        report_file, insights = generate_text_report(results, week_start, week_end)

        # Step 4: Send email (optional)
        email_sent = send_email_report(report_file, insights, week_start)

        # Summary
        print(f"\n{'='*70}")
        print(f"WEEKLY REPORT COMPLETE")
        print(f"{'='*70}")
        print(f"✓ Articles collected: {len(articles)}")
        print(f"✓ Articles analyzed: {len(results)}")
        print(f"✓ Report saved: {report_file}")
        print(f"✓ Email sent: {'Yes' if email_sent else 'No (check config)'}")

        print(f"\n{'='*70}")
        print(f"TO USE IN PRODUCTION:")
        print(f"{'='*70}")
        print(f"1. Get NewsAPI key: https://newsapi.org/register")
        print(f"2. Add to .env: export NEWSAPI_KEY='your-key'")
        print(f"3. When AI provider is ready, switch analyzer in this script")
        print(f"   (See CORPORATE_SOLUTION.md for options)")

        return 0

    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
