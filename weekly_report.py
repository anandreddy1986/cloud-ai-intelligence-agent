#!/usr/bin/env python3
"""
Weekly Cloud AI Market Intelligence Report
Runs automatically every Friday to generate market analysis.
"""

import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


def load_environment():
    """Load environment variables from .env file."""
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


def collect_news(days=7):
    """Collect cloud AI news from the past week."""
    from agents.collector_news import NewsCollector

    print(f"\n{'='*70}")
    print(f"STEP 1: COLLECTING NEWS")
    print(f"{'='*70}")

    collector = NewsCollector()
    articles = collector.collect(days=days)

    return articles


def analyze_articles(articles):
    """Analyze articles with Mock AI (no API calls)."""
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

        f.write(f"\n{'='*70}\n")
        f.write("KEY INSIGHTS\n")
        f.write("="*70 + "\n\n")

        for i, insight in enumerate(insights[:5], 1):
            f.write(f"{i}. {insight}\n\n")

        f.write(f"\n{'='*70}\n")
        f.write("VENDOR ANALYSIS\n")
        f.write("="*70 + "\n\n")

        for vendor, analyses in by_vendor.items():
            f.write(f"{vendor.replace('_', ' ').title()}:\n")
            for analysis in analyses[:1]:  # First article per vendor
                f.write(f"  • {analysis.get('article_title', 'N/A')}\n")
                f.write(f"    Type: {analysis.get('type', 'N/A')}\n")
                f.write(f"    Significance: {analysis.get('significance', 'N/A')}\n")
                f.write(f"    Analysis: {analysis.get('strategic_analysis', 'N/A')[:200]}...\n")
            f.write("\n")

        f.write(f"\n{'='*70}\n")
        f.write("LINKEDIN POST IDEAS\n")
        f.write("="*70 + "\n\n")

        for insight in insights[:3]:
            f.write(f"• {insight}\n\n")

    print(f"✓ Text report saved: {report_file}")
    return report_file, insights


def send_email_report(report_file, insights, week_start):
    """Send email with report."""
    from agents.email_sender import EmailSender

    print(f"\n{'='*70}")
    print(f"STEP 3: SENDING EMAIL")
    print(f"{'='*70}")

    sender = EmailSender()

    # For now, send text report as email body
    # (PDF generation will be added in Phase 2)

    # Create simple text email
    import smtplib
    from email.mime.multipart import MIMEMultipart
    from email.mime.text import MIMEText

    msg = MIMEMultipart()
    msg['From'] = sender.config['sender_email']
    msg['To'] = sender.config['recipient_email']
    msg['Subject'] = f"Weekly Cloud AI Insights – {week_start} | {insights[0][:50]}..." if insights else f"Weekly Cloud AI Insights – {week_start}"

    # Read report file
    with open(report_file) as f:
        body = f.read()

    msg.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP(sender.config['smtp_server'], sender.config['smtp_port']) as server:
            server.starttls()
            server.login(sender.config['sender_email'], sender.config['smtp_password'])
            server.send_message(msg)

        print(f"✓ Email sent to {sender.config['recipient_email']}")
        return True

    except Exception as e:
        print(f"✗ Email failed: {e}")
        return False


def main():
    """Run weekly report generation."""
    print(f"\n{'='*70}")
    print(f"WEEKLY CLOUD AI MARKET INTELLIGENCE REPORT")
    print(f"{'='*70}")

    # Load environment
    load_environment()

    # Calculate date range
    today = datetime.now()
    week_start = (today - timedelta(days=7)).strftime("%Y-%m-%d")
    week_end = today.strftime("%Y-%m-%d")

    print(f"\nPeriod: {week_start} to {week_end}")
    print(f"Project: {os.getenv('ANTHROPIC_VERTEX_PROJECT_ID', 'NOT SET')}")
    print(f"Region: {os.getenv('GOOGLE_CLOUD_REGION', 'us-east5')}")

    try:
        # Step 1: Collect news
        articles = collect_news(days=7)

        if not articles:
            print("\n✗ No articles collected. Exiting.")
            return 1

        # Step 2: Analyze
        results = analyze_articles(articles)

        # Step 3: Generate report
        report_file, insights = generate_text_report(results, week_start, week_end)

        # Step 4: Send email
        email_sent = send_email_report(report_file, insights, week_start)

        # Summary
        print(f"\n{'='*70}")
        print(f"WEEKLY REPORT COMPLETE")
        print(f"{'='*70}")
        print(f"✓ Articles collected: {len(articles)}")
        print(f"✓ Articles analyzed: {len(results)}")
        print(f"✓ Report saved: {report_file}")
        print(f"✓ Email sent: {'Yes' if email_sent else 'No'}")

        return 0

    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
