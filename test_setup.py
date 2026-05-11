#!/usr/bin/env python3
"""
Setup Test Script
Verifies all components are working correctly.
"""

import sys
from pathlib import Path


def test_environment():
    """Test environment variables."""
    import os

    print("\n" + "="*60)
    print("TESTING ENVIRONMENT CONFIGURATION")
    print("="*60)

    # Load .env file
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
        print("✓ .env file loaded")
    else:
        print("⚠️  .env file not found")

    # Check Vertex AI configuration
    vertex_project = os.getenv("ANTHROPIC_VERTEX_PROJECT_ID") or os.getenv("GOOGLE_CLOUD_PROJECT")
    vertex_region = os.getenv("GOOGLE_CLOUD_REGION", "us-east5")

    print(f"\nVertex AI Configuration:")
    if vertex_project:
        print(f"  ✓ Project ID: {vertex_project}")
    else:
        print(f"  ✗ Project ID: NOT SET")
        print(f"    Set: export ANTHROPIC_VERTEX_PROJECT_ID=itpc-gcp-core-pe-eng-claude")

    print(f"  ✓ Region: {vertex_region}")

    # Check email configuration
    print(f"\nEmail Configuration:")
    env_email = Path(".env_email")
    if env_email.exists():
        print(f"  ✓ .env_email found")
        # Load it
        with open(env_email) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.replace('export ', '').strip()
                    os.environ[key] = value

        sender = os.getenv("SENDER_EMAIL")
        recipient = os.getenv("RECIPIENT_EMAIL")
        smtp_pass = os.getenv("SMTP_PASSWORD")

        if sender:
            print(f"  ✓ Sender: {sender}")
        else:
            print(f"  ✗ Sender email not set")

        if recipient:
            print(f"  ✓ Recipient: {recipient}")
        else:
            print(f"  ✗ Recipient email not set")

        if smtp_pass:
            print(f"  ✓ SMTP password set ({len(smtp_pass)} chars)")
        else:
            print(f"  ✗ SMTP password not set")
    else:
        print(f"  ✗ .env_email not found")

    return vertex_project is not None


def test_dependencies():
    """Test Python dependencies."""
    print("\n" + "="*60)
    print("TESTING PYTHON DEPENDENCIES")
    print("="*60)

    required = [
        ('anthropic', 'Anthropic SDK with Vertex AI support'),
        ('yaml', 'YAML configuration parser'),
        ('requests', 'HTTP client'),
    ]

    all_good = True

    for module, description in required:
        try:
            __import__(module)
            print(f"  ✓ {module:20s} - {description}")
        except ImportError:
            print(f"  ✗ {module:20s} - MISSING")
            all_good = False

    if not all_good:
        print("\n⚠️  Missing dependencies. Install with:")
        print("   pip install -r requirements.txt")

    return all_good


def test_vertex_ai():
    """Test Vertex AI connection."""
    import os

    print("\n" + "="*60)
    print("TESTING VERTEX AI CONNECTION")
    print("="*60)

    project_id = os.getenv("ANTHROPIC_VERTEX_PROJECT_ID") or os.getenv("GOOGLE_CLOUD_PROJECT")
    region = os.getenv("GOOGLE_CLOUD_REGION", "us-east5")

    if not project_id:
        print("✗ Cannot test - project ID not set")
        return False

    try:
        from anthropic import AnthropicVertex

        print(f"\nConnecting to Vertex AI...")
        print(f"  Project: {project_id}")
        print(f"  Region: {region}")

        client = AnthropicVertex(
            region=region,
            project_id=project_id
        )

        print("\n  Sending test request...")
        response = client.messages.create(
            model="claude-sonnet-4-6@20250514",
            max_tokens=50,
            messages=[
                {"role": "user", "content": "Say 'Hello from Vertex AI!'"}
            ]
        )

        result = response.content[0].text
        print(f"\n✓ SUCCESS! Response: {result}")

        if hasattr(response, 'usage'):
            print(f"\n  Token usage:")
            print(f"    Input: {response.usage.input_tokens}")
            print(f"    Output: {response.usage.output_tokens}")

        return True

    except Exception as e:
        print(f"\n✗ FAILED: {e}")
        print("\nTroubleshooting:")
        print("1. Verify you're authenticated: gcloud auth application-default print-access-token")
        print("2. Check project ID: gcloud config get-value project")
        print("3. Enable Vertex AI API: gcloud services enable aiplatform.googleapis.com")
        return False


def test_email():
    """Test email configuration."""
    print("\n" + "="*60)
    print("TESTING EMAIL CONFIGURATION")
    print("="*60)

    try:
        from agents.email_sender import EmailSender

        print("\nInitializing email sender...")
        sender = EmailSender()

        print("✓ Configuration loaded")
        print(f"  From: {sender.config['sender_email']}")
        print(f"  To: {sender.config['recipient_email']}")
        print(f"  SMTP: {sender.config['smtp_server']}:{sender.config['smtp_port']}")

        print("\nWould you like to send a test email? (y/n): ", end='')
        response = input().strip().lower()

        if response == 'y':
            success = sender.send_test_email()
            return success
        else:
            print("Skipping email test")
            return True

    except Exception as e:
        print(f"✗ FAILED: {e}")
        return False


def test_data_collection():
    """Test news collector (with mock data)."""
    print("\n" + "="*60)
    print("TESTING DATA COLLECTION")
    print("="*60)

    try:
        from agents.collector_news import NewsCollector

        print("\nRunning news collector (mock mode)...")
        collector = NewsCollector()
        articles = collector.collect(days=7)

        if articles:
            print(f"\n✓ Collected {len(articles)} articles")
            print(f"\nSample article:")
            print(f"  Title: {articles[0]['title']}")
            print(f"  Vendor: {articles[0]['vendor']}")
            print(f"  Signal: {articles[0]['signal_type']}")
            return True
        else:
            print("✗ No articles collected")
            return False

    except Exception as e:
        print(f"✗ FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("\n" + "="*70)
    print(" CLOUD AI INTELLIGENCE AGENT - SETUP TEST")
    print("="*70)

    tests = [
        ("Environment", test_environment),
        ("Dependencies", test_dependencies),
        ("Vertex AI", test_vertex_ai),
        ("Data Collection", test_data_collection),
        ("Email", test_email),
    ]

    results = []

    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except KeyboardInterrupt:
            print("\n\nTest interrupted by user")
            break
        except Exception as e:
            print(f"\n✗ Unexpected error in {name}: {e}")
            results.append((name, False))

    # Summary
    print("\n" + "="*70)
    print(" TEST SUMMARY")
    print("="*70)

    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"  {status:8s} - {name}")

    passed = sum(1 for _, r in results if r)
    total = len(results)

    print(f"\nPassed: {passed}/{total}")

    if passed == total:
        print("\n🎉 All tests passed! You're ready to run the weekly report.")
        print("\nNext steps:")
        print("  1. Set up cron/launchd for Friday automation")
        print("  2. Or run manually: python3 generate_weekly_report.py")
        return 0
    else:
        print("\n⚠️  Some tests failed. Fix the issues above before proceeding.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
