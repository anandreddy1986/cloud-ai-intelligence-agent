#!/usr/bin/env python3
"""
Analysis Agent - Vertex AI Version
Analyzes cloud AI market data using Claude via Google Vertex AI.
Uses your existing GCP project: itpc-gcp-core-pe-eng-claude
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
from anthropic import AnthropicVertex
import yaml


class CloudAIMarketAnalyzer:
    """Analyzes cloud AI announcements and trends using Claude via Vertex AI."""

    def __init__(
        self,
        model: str = "claude-sonnet-4-6@20250514",
        config_path: str = "config/vendors.yaml",
        project_id: Optional[str] = None,
        region: str = "us-east5"
    ):
        """
        Initialize analyzer with Vertex AI.

        Args:
            model: Claude model ID on Vertex AI
            config_path: Path to vendors configuration
            project_id: GCP project ID (or set ANTHROPIC_VERTEX_PROJECT_ID env var)
            region: GCP region (default: us-east5)
        """
        # Get project ID from environment (same as your kernel project)
        self.project_id = (
            project_id or
            os.environ.get("ANTHROPIC_VERTEX_PROJECT_ID") or
            os.environ.get("GOOGLE_CLOUD_PROJECT")
        )

        if not self.project_id:
            raise ValueError(
                "GCP project ID required. Set ANTHROPIC_VERTEX_PROJECT_ID or "
                "GOOGLE_CLOUD_PROJECT environment variable"
            )

        self.region = region
        self.model = model

        print(f"Initializing Vertex AI Analyzer...")
        print(f"  Project: {self.project_id}")
        print(f"  Region: {self.region}")
        print(f"  Model: {self.model}")

        # Initialize Vertex AI client (uses Application Default Credentials)
        # Same pattern as your kernel project
        self.client = AnthropicVertex(
            region=self.region,
            project_id=self.project_id
        )

        # Load vendor configurations for context
        with open(config_path) as f:
            self.vendors = yaml.safe_load(f)

    def _get_vendor_context(self, vendor: str) -> str:
        """
        Get cached context about a cloud AI vendor.

        This will be used with prompt caching to avoid re-sending
        vendor descriptions on every request.
        """
        # Find vendor in config
        vendor_data = None
        for category in self.vendors.values():
            if vendor in category:
                vendor_data = category[vendor]
                break

        if not vendor_data:
            return f"# Unknown Vendor: {vendor}\n\nNo configuration found."

        context = f"""# {vendor_data.get('name', vendor)}

## Company
{vendor_data.get('company', 'N/A')}

## Category
{list(self.vendors.keys())[0] if vendor in list(self.vendors.values())[0] else 'Unknown'}

## Key Products/Keywords
{', '.join(vendor_data.get('keywords', []))}

## Resources
- Website: {vendor_data.get('url', 'N/A')}
- Blog: {vendor_data.get('blog_url', 'N/A')}
- Documentation: {vendor_data.get('docs_url', 'N/A')}

## Analysis Focus
Provide vendor-neutral strategic analysis suitable for enterprise decision-makers evaluating cloud AI platforms.
"""
        return context

    def analyze_article(
        self,
        article: Dict,
        vendor: str
    ) -> Dict:
        """
        Analyze a news article using Claude via Vertex AI.

        Args:
            article: Article metadata and content
            vendor: Vendor name for context

        Returns:
            Analysis results with strategic insights
        """
        vendor_context = self._get_vendor_context(vendor)

        # Create analysis prompt
        analysis_prompt = f"""You are a cloud AI industry analyst specializing in vendor-neutral market intelligence for enterprise decision-makers.

Review the following news article and provide a strategic analysis.

**Article Information:**
- Title: {article.get('title', 'N/A')}
- Source: {article.get('source', 'N/A')}
- Published: {article.get('published_at', 'N/A')}
- URL: {article.get('url', 'N/A')}

**Content:**
{article.get('description', '')}

{article.get('content', '')[:4000]}

Analyze this article and provide:

1. **Type**: product_launch | feature_update | pricing_change | partnership | acquisition | strategic_shift | market_trend
2. **Significance**: game_changer | major | moderate | minor
3. **Market Impact**: enterprise_adoption | developer_ecosystem | competitive_response | market_expansion | regulatory
4. **Strategic Analysis**: 2-3 sentence vendor-neutral analysis explaining what this means for enterprise CTOs/CIOs evaluating cloud AI platforms
5. **Key Technical Points**: Bulleted list of specific technical capabilities or changes (3-5 points)
6. **Competitive Implications**: How does this affect the competitive landscape? What does it signal about vendor strategy?
7. **Enterprise Implications**: What should enterprise buyers consider? (cost, migration, risk, opportunity)
8. **LinkedIn Insight**: One provocative question or contrarian insight suitable for a LinkedIn post aimed at cloud AI decision-makers

Respond in JSON format:
{{
  "type": "...",
  "significance": "...",
  "market_impact": "...",
  "strategic_analysis": "...",
  "key_technical_points": ["...", "..."],
  "competitive_implications": "...",
  "enterprise_implications": "...",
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
                        "text": "You are a vendor-neutral cloud AI market analyst and strategic advisor. Your audience is enterprise CTOs, CIOs, and product managers evaluating cloud AI platforms. Provide objective, strategic analysis that helps decision-makers understand market dynamics, competitive positioning, and business implications.",
                    },
                    {
                        "type": "text",
                        "text": vendor_context,
                        "cache_control": {"type": "ephemeral"}  # Prompt caching for cost savings
                    }
                ],
                messages=[
                    {"role": "user", "content": analysis_prompt}
                ]
            )

            # Parse JSON response
            analysis_text = response.content[0].text

            # Try to parse JSON (might be wrapped in markdown code blocks)
            if "```json" in analysis_text:
                analysis_text = analysis_text.split("```json")[1].split("```")[0].strip()
            elif "```" in analysis_text:
                analysis_text = analysis_text.split("```")[1].split("```")[0].strip()

            analysis = json.loads(analysis_text)

            # Add metadata
            analysis["article_title"] = article.get('title', 'N/A')
            analysis["article_url"] = article.get('url', 'N/A')
            analysis["vendor"] = vendor
            analysis["analyzed_at"] = datetime.now().isoformat()
            analysis["model_used"] = self.model
            analysis["vertex_ai"] = {
                "region": self.region,
                "project_id": self.project_id
            }

            # Track token usage if available
            if hasattr(response, 'usage'):
                analysis["token_usage"] = {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens,
                    "cache_creation_input_tokens": getattr(response.usage, 'cache_creation_input_tokens', 0),
                    "cache_read_input_tokens": getattr(response.usage, 'cache_read_input_tokens', 0)
                }

            return analysis

        except json.JSONDecodeError as e:
            print(f"⚠️  JSON parse error: {e}")
            print(f"Response text: {analysis_text[:200]}...")
            return {
                "error": "json_parse_error",
                "error_details": str(e),
                "article_title": article.get('title', 'Unknown'),
                "raw_response": analysis_text[:500]
            }

        except Exception as e:
            print(f"✗ Error analyzing article: {e}")
            return {
                "error": str(e),
                "article_title": article.get('title', 'Unknown')
            }

    def analyze_batch(
        self,
        articles: List[Dict],
        limit: Optional[int] = None
    ) -> List[Dict]:
        """
        Analyze multiple articles in batch.

        Args:
            articles: List of articles to analyze
            limit: Maximum number to analyze (for testing)

        Returns:
            List of analysis results
        """
        if limit:
            articles = articles[:limit]

        print(f"\n{'='*60}")
        print(f"ANALYZING {len(articles)} ARTICLES")
        print(f"{'='*60}")

        results = []

        for i, article in enumerate(articles, 1):
            vendor = article.get('vendor', 'unknown')

            print(f"\n[{i}/{len(articles)}] Analyzing: {article.get('title', 'Unknown')[:60]}...")
            print(f"  Vendor: {vendor}")

            result = self.analyze_article(article, vendor)

            if 'error' not in result:
                print(f"  ✓ Type: {result.get('type')}, Significance: {result.get('significance')}")

                # Show token usage if available
                if 'token_usage' in result:
                    usage = result['token_usage']
                    cache_read = usage.get('cache_read_input_tokens', 0)
                    print(f"  📊 Tokens: {usage['input_tokens']} in, {usage['output_tokens']} out", end="")
                    if cache_read > 0:
                        print(f" (💰 {cache_read} cached)")
                    else:
                        print()
            else:
                print(f"  ✗ Error: {result.get('error')}")

            results.append(result)

        # Save results
        self._save_results(results)

        # Print summary
        print(f"\n{'='*60}")
        print(f"ANALYSIS COMPLETE")
        print(f"{'='*60}")
        print(f"Total analyzed: {len(results)}")

        successful = [r for r in results if 'error' not in r]
        print(f"Successful: {len(successful)}")
        print(f"Errors: {len(results) - len(successful)}")

        # Show significance breakdown
        if successful:
            significance_counts = {}
            for r in successful:
                sig = r.get('significance', 'unknown')
                significance_counts[sig] = significance_counts.get(sig, 0) + 1

            print("\nSignificance Breakdown:")
            for sig, count in sorted(significance_counts.items(), key=lambda x: -x[1]):
                print(f"  {sig}: {count}")

        return results

    def _save_results(self, results: List[Dict]):
        """Save analysis results to data directory."""
        today = datetime.now().strftime("%Y-%m-%d")
        data_dir = Path("data/processed") / today
        data_dir.mkdir(parents=True, exist_ok=True)

        output_file = data_dir / "analysis_results.json"

        with open(output_file, 'w') as f:
            json.dump({
                'analyzed_at': datetime.now().isoformat(),
                'model': self.model,
                'project_id': self.project_id,
                'region': self.region,
                'result_count': len(results),
                'results': results
            }, f, indent=2)

        print(f"\n✓ Results saved to: {output_file}")


def main():
    """CLI entry point for testing."""
    import argparse

    parser = argparse.ArgumentParser(description='Analyze cloud AI news with Vertex AI')
    parser.add_argument('--input', help='Input JSON file with articles')
    parser.add_argument('--limit', type=int, help='Limit number of articles to analyze')
    parser.add_argument('--project-id', help='GCP project ID')
    parser.add_argument('--region', default='us-east5', help='GCP region')
    parser.add_argument('--model', default='claude-sonnet-4-6@20250514', help='Claude model')

    args = parser.parse_args()

    # Load articles
    if args.input:
        with open(args.input) as f:
            data = json.load(f)
            articles = data.get('articles', [])
    else:
        # Load most recent collection
        raw_dirs = sorted(Path("data/raw").glob("*"), reverse=True)
        if raw_dirs:
            latest_file = raw_dirs[0] / "news_articles.json"
            if latest_file.exists():
                with open(latest_file) as f:
                    data = json.load(f)
                    articles = data.get('articles', [])
                print(f"Using latest data: {latest_file}")
            else:
                print("No articles found. Run collector_news.py first.")
                return
        else:
            print("No data found. Run collector_news.py first.")
            return

    # Initialize analyzer
    analyzer = CloudAIMarketAnalyzer(
        model=args.model,
        project_id=args.project_id,
        region=args.region
    )

    # Analyze
    results = analyzer.analyze_batch(articles, limit=args.limit)

    print(f"\n✓ Analysis complete. Check data/processed/ for results.")


if __name__ == "__main__":
    main()
