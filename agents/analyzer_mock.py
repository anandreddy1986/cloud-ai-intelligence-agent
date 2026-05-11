#!/usr/bin/env python3
"""
Mock Analysis Agent
Simulates AI analysis for testing without API calls.
Perfect for building/testing the system before AI provider is ready.
"""

import json
import random
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
import yaml


class CloudAIMarketAnalyzerMock:
    """Mock analyzer for testing without live API calls."""

    def __init__(self, config_path: str = "config/vendors.yaml"):
        """Initialize mock analyzer."""
        print(f"Initializing Mock Analyzer...")
        print(f"  Mode: Simulation (no API calls)")

        # Load vendor configurations
        with open(config_path) as f:
            self.vendors = yaml.safe_load(f)

        # Mock analysis templates
        self.templates = {
            'google_vertex_ai': {
                'strategic_analysis': "Google's Vertex AI expansion addresses the enterprise MLOps gap by unifying model training, deployment, and governance in a single platform, competing directly with AWS Bedrock's model variety approach and Azure's productivity integration.",
                'competitive_implications': "Google positions Vertex AI to compete through superior MLOps and custom training capabilities, betting that enterprises will value platform maturity over raw model access.",
                'linkedin_insight': "Is Google's bet on MLOps maturity over model variety the right strategy when AWS and Azure are racing to add every foundation model?"
            },
            'aws_bedrock': {
                'strategic_analysis': "AWS Bedrock's expansion of its foundation model catalog reinforces its strategy of providing maximum choice and vendor flexibility, contrasting with Google's custom training focus.",
                'competitive_implications': "AWS differentiates through model variety and serverless simplicity, appealing to enterprises that want consumption-based access without deep ML engineering.",
                'linkedin_insight': "AWS Bedrock now offers 30+ models. But does more choice actually help enterprises, or just create analysis paralysis?"
            },
            'azure_ai_studio': {
                'strategic_analysis': "Microsoft's Azure AI Studio integration signals a strategy to embed AI deeply into the Microsoft ecosystem, leveraging the OpenAI partnership while providing enterprise governance.",
                'competitive_implications': "Microsoft leverages its OpenAI partnership and productivity ecosystem, targeting enterprises that want AI embedded in existing workflows rather than standalone platforms.",
                'linkedin_insight': "Microsoft's Azure AI Studio bets on ecosystem lock-in over platform flexibility. Is this the future or a warning?"
            },
            'openai': {
                'strategic_analysis': "OpenAI's Enterprise API moves upmarket with dedicated capacity and private deployments, challenging hyperscaler platforms on customization while maintaining cloud agnosticism.",
                'competitive_implications': "OpenAI moves upmarket with enterprise features, challenging hyperscaler platforms while maintaining cloud-agnostic positioning through Azure partnership.",
                'linkedin_insight': "OpenAI wants $2M/year for dedicated capacity. At what point does 'direct from the source' become more expensive than hyperscaler markup?"
            },
            'anthropic': {
                'strategic_analysis': "Anthropic's multi-cloud strategy positions Claude as platform-agnostic, available through both AWS Bedrock and Google Vertex AI, appealing to enterprises with multi-cloud commitments.",
                'competitive_implications': "Anthropic's multi-cloud strategy positions Claude as the Switzerland option, avoiding platform lock-in while competing within hyperscaler marketplaces.",
                'linkedin_insight': "Anthropic is available everywhere (AWS, GCP, direct). Is multi-cloud availability a strength or admission of no platform advantage?"
            }
        }

    def analyze_article(self, article: Dict, vendor: str) -> Dict:
        """Generate mock analysis for an article."""

        # Get template or use generic
        template = self.templates.get(vendor, {
            'strategic_analysis': f"Strategic update from {vendor} addressing market dynamics.",
            'competitive_implications': f"{vendor} continues to evolve its platform strategy.",
            'linkedin_insight': f"What does {vendor}'s latest move mean for enterprise AI strategy?"
        })

        # Randomize some values for variety
        types = ['product_launch', 'feature_update', 'pricing_change', 'partnership', 'strategic_shift']
        significances = ['game_changer', 'major', 'moderate', 'minor']
        impacts = ['enterprise_adoption', 'developer_ecosystem', 'competitive_response', 'market_expansion']

        analysis = {
            'type': types[hash(article.get('title', '')) % len(types)],
            'significance': significances[hash(article.get('source', '')) % len(significances)],
            'market_impact': impacts[hash(vendor) % len(impacts)],
            'strategic_analysis': template['strategic_analysis'],
            'key_technical_points': [
                f"Enhanced {vendor.replace('_', ' ')} capabilities",
                "Improved enterprise governance and compliance",
                "Integration with existing cloud infrastructure",
                "Competitive pricing adjustments"
            ],
            'competitive_implications': template['competitive_implications'],
            'enterprise_implications': f"Enterprises evaluating {vendor.replace('_', ' ')} should consider this update in context of their broader cloud AI strategy and existing infrastructure commitments.",
            'linkedin_insight': template['linkedin_insight'],
            'article_title': article.get('title', 'N/A'),
            'article_url': article.get('url', 'N/A'),
            'vendor': vendor,
            'analyzed_at': datetime.now().isoformat(),
            'model_used': 'mock-analyzer-v1.0'
        }

        return analysis

    def analyze_batch(self, articles: List[Dict], limit: Optional[int] = None) -> List[Dict]:
        """Analyze multiple articles (mock mode)."""
        if limit:
            articles = articles[:limit]

        print(f"\n{'='*60}")
        print(f"ANALYZING {len(articles)} ARTICLES (MOCK MODE)")
        print(f"{'='*60}")
        print(f"\n⚠️  Running in SIMULATION mode - no live API calls")
        print(f"   Results are generated from templates for testing\n")

        results = []

        for i, article in enumerate(articles, 1):
            vendor = article.get('vendor', 'unknown')

            print(f"\n[{i}/{len(articles)}] Analyzing: {article.get('title', 'Unknown')[:60]}...")
            print(f"  Vendor: {vendor}")

            result = self.analyze_article(article, vendor)

            print(f"  ✓ Type: {result.get('type')}, Significance: {result.get('significance')}")

            results.append(result)

        # Save results
        self._save_results(results)

        print(f"\n{'='*60}")
        print(f"ANALYSIS COMPLETE (MOCK)")
        print(f"{'='*60}")
        print(f"Total analyzed: {len(results)}")
        print(f"Note: These are simulated results for testing")

        return results

    def _save_results(self, results: List[Dict]):
        """Save mock analysis results."""
        today = datetime.now().strftime("%Y-%m-%d")
        data_dir = Path("data/processed") / today
        data_dir.mkdir(parents=True, exist_ok=True)

        output_file = data_dir / "analysis_results_mock.json"

        with open(output_file, 'w') as f:
            json.dump({
                'analyzed_at': datetime.now().isoformat(),
                'model': 'mock-analyzer-v1.0',
                'mode': 'simulation',
                'result_count': len(results),
                'results': results
            }, f, indent=2)

        print(f"\n✓ Mock results saved to: {output_file}")


def main():
    """CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Mock analyzer for testing')
    parser.add_argument('--input', help='Input JSON file with articles')
    parser.add_argument('--limit', type=int, help='Limit number of articles')

    args = parser.parse_args()

    # Load articles
    if args.input:
        with open(args.input) as f:
            data = json.load(f)
            articles = data.get('articles', [])
    else:
        # Load most recent
        raw_dirs = sorted(Path("data/raw").glob("*"), reverse=True)
        if raw_dirs:
            latest_files = list(raw_dirs[0].glob("*.json"))
            if latest_files:
                with open(latest_files[0]) as f:
                    data = json.load(f)
                    articles = data.get('articles', [])
                print(f"Using latest data: {latest_files[0]}")
            else:
                print("No articles found. Run collector first.")
                return
        else:
            print("No data found. Run collector first.")
            return

    # Analyze
    analyzer = CloudAIMarketAnalyzerMock()
    results = analyzer.analyze_batch(articles, limit=args.limit)

    print(f"\n✓ Mock analysis complete.")
    print(f"\nTo use real AI analysis, set up one of:")
    print(f"  - Google Gemini: python3 agents/analyzer_gemini.py")
    print(f"  - Anthropic API: python3 agents/analyzer_anthropic.py")


if __name__ == "__main__":
    main()
