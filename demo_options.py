#!/usr/bin/env python3
"""
Demo with Multiple AI Provider Options
Automatically tries available options in order: Gemini → Mock
"""

import os
import sys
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


def check_gemini_available():
    """Check if Gemini on Vertex AI is available."""
    try:
        import vertexai
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT") or os.getenv("ANTHROPIC_VERTEX_PROJECT_ID")
        if not project_id:
            return False, "No GCP project ID set"

        # Try to initialize
        vertexai.init(project=project_id, location="us-east5")
        return True, "Gemini available"
    except Exception as e:
        return False, str(e)


def run_demo():
    """Run demo with best available AI provider."""
    from demo_vertex_ai_auto import (
        create_vertex_ai_focused_articles,
        save_demo_data,
        generate_strategic_report
    )

    print(f"\n{'='*70}")
    print(f"CLOUD AI MARKET INTELLIGENCE DEMO")
    print(f"{'='*70}")

    load_environment()

    # Create demo articles
    print(f"\n[1/3] Creating demo articles...")
    articles = create_vertex_ai_focused_articles()
    save_demo_data(articles)
    print(f"✓ Created {len(articles)} articles")

    # Try analyzers in order
    print(f"\n[2/3] Analyzing with AI...")

    # Option 1: Try Gemini
    gemini_available, gemini_msg = check_gemini_available()

    if gemini_available:
        print(f"\n✓ Using Google Gemini on Vertex AI")
        try:
            from agents.analyzer_gemini import CloudAIMarketAnalyzerGemini
            analyzer = CloudAIMarketAnalyzerGemini()
            results = analyzer.analyze_batch(articles, limit=5)
        except Exception as e:
            print(f"✗ Gemini failed: {e}")
            print(f"\nFalling back to mock analyzer...")
            from agents.analyzer_mock import CloudAIMarketAnalyzerMock
            analyzer = CloudAIMarketAnalyzerMock()
            results = analyzer.analyze_batch(articles, limit=5)
    else:
        print(f"⚠️  Gemini not available: {gemini_msg}")
        print(f"\n✓ Using Mock Analyzer (simulation mode)")
        from agents.analyzer_mock import CloudAIMarketAnalyzerMock
        analyzer = CloudAIMarketAnalyzerMock()
        results = analyzer.analyze_batch(articles, limit=5)

    # Generate report
    print(f"\n[3/3] Generating strategic report...")
    generate_strategic_report(results)

    print(f"\n{'='*70}")
    print(f"DEMO COMPLETE")
    print(f"{'='*70}")
    print(f"\nNext steps:")
    print(f"  - Review results in data/processed/")
    print(f"  - Set up Friday automation: bash setup_automation.sh")
    print(f"  - Or run weekly: python3 weekly_report.py")


if __name__ == "__main__":
    run_demo()
