#!/usr/bin/env python3
"""
Analysis Agent - Google Gemini Version
Uses Google's Gemini models on Vertex AI (always available in corporate GCP).
"""

import os
import json
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
import yaml


class CloudAIMarketAnalyzerGemini:
    """Analyzes cloud AI announcements using Gemini via Vertex AI."""

    def __init__(
        self,
        model: str = "gemini-1.5-pro",
        config_path: str = "config/vendors.yaml",
        project_id: Optional[str] = None,
        location: str = "us-east5"
    ):
        """
        Initialize analyzer with Gemini on Vertex AI.

        Args:
            model: Gemini model name (gemini-1.5-pro, gemini-1.5-flash)
            config_path: Path to vendors configuration
            project_id: GCP project ID
            location: GCP region
        """
        self.project_id = (
            project_id or
            os.environ.get("ANTHROPIC_VERTEX_PROJECT_ID") or
            os.environ.get("GOOGLE_CLOUD_PROJECT")
        )

        if not self.project_id:
            raise ValueError("GCP project ID required")

        self.location = location
        self.model = model

        print(f"Initializing Gemini Analyzer...")
        print(f"  Project: {self.project_id}")
        print(f"  Location: {self.location}")
        print(f"  Model: {self.model}")

        # Initialize Vertex AI
        import vertexai
        vertexai.init(project=self.project_id, location=self.location)

        # Import Gemini
        from vertexai.generative_models import GenerativeModel
        self.client = GenerativeModel(self.model)

        # Load vendor configurations
        with open(config_path) as f:
            self.vendors = yaml.safe_load(f)

    def _get_vendor_context(self, vendor: str) -> str:
        """Get vendor context for analysis."""
        vendor_data = None
        for category in self.vendors.values():
            if vendor in category:
                vendor_data = category[vendor]
                break

        if not vendor_data:
            return f"# Unknown Vendor: {vendor}"

        context = f"""Vendor: {vendor_data.get('name', vendor)}
Company: {vendor_data.get('company', 'N/A')}
Keywords: {', '.join(vendor_data.get('keywords', []))}
"""
        return context

    def analyze_article(self, article: Dict, vendor: str) -> Dict:
        """
        Analyze article using Gemini.

        Args:
            article: Article metadata and content
            vendor: Vendor name

        Returns:
            Analysis results
        """
        vendor_context = self._get_vendor_context(vendor)

        prompt = f"""You are a cloud AI industry analyst providing vendor-neutral market intelligence.

{vendor_context}

Article:
Title: {article.get('title', 'N/A')}
Source: {article.get('source', 'N/A')}
Date: {article.get('published_at', 'N/A')}

Content:
{article.get('description', '')}
{article.get('content', '')[:4000]}

Analyze this article and provide strategic insights in JSON format:

{{
  "type": "product_launch | feature_update | pricing_change | partnership | acquisition | strategic_shift",
  "significance": "game_changer | major | moderate | minor",
  "market_impact": "enterprise_adoption | developer_ecosystem | competitive_response | market_expansion",
  "strategic_analysis": "2-3 sentence vendor-neutral analysis for enterprise CTOs/CIOs",
  "key_technical_points": ["point 1", "point 2", "point 3"],
  "competitive_implications": "How this affects competitive landscape and vendor strategy",
  "enterprise_implications": "What enterprise buyers should consider",
  "linkedin_insight": "Provocative question or contrarian insight for LinkedIn (one sentence)"
}}

Respond with ONLY the JSON, no additional text."""

        try:
            response = self.client.generate_content(prompt)
            analysis_text = response.text

            # Parse JSON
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

            return analysis

        except json.JSONDecodeError as e:
            print(f"⚠️  JSON parse error: {e}")
            return {
                "error": "json_parse_error",
                "error_details": str(e),
                "article_title": article.get('title', 'Unknown'),
                "raw_response": analysis_text[:500] if 'analysis_text' in locals() else 'No response'
            }

        except Exception as e:
            print(f"✗ Error analyzing article: {e}")
            return {
                "error": str(e),
                "article_title": article.get('title', 'Unknown')
            }

    def analyze_batch(self, articles: List[Dict], limit: Optional[int] = None) -> List[Dict]:
        """Analyze multiple articles."""
        if limit:
            articles = articles[:limit]

        print(f"\n{'='*60}")
        print(f"ANALYZING {len(articles)} ARTICLES WITH GEMINI")
        print(f"{'='*60}")

        results = []

        for i, article in enumerate(articles, 1):
            vendor = article.get('vendor', 'unknown')

            print(f"\n[{i}/{len(articles)}] Analyzing: {article.get('title', 'Unknown')[:60]}...")
            print(f"  Vendor: {vendor}")

            result = self.analyze_article(article, vendor)

            if 'error' not in result:
                print(f"  ✓ Type: {result.get('type')}, Significance: {result.get('significance')}")
            else:
                print(f"  ✗ Error: {result.get('error')}")

            results.append(result)

        # Save results
        self._save_results(results)

        print(f"\n{'='*60}")
        print(f"ANALYSIS COMPLETE")
        print(f"{'='*60}")
        print(f"Total analyzed: {len(results)}")

        successful = [r for r in results if 'error' not in r]
        print(f"Successful: {len(successful)}")
        print(f"Errors: {len(results) - len(successful)}")

        return results

    def _save_results(self, results: List[Dict]):
        """Save analysis results."""
        today = datetime.now().strftime("%Y-%m-%d")
        data_dir = Path("data/processed") / today
        data_dir.mkdir(parents=True, exist_ok=True)

        output_file = data_dir / "analysis_results.json"

        with open(output_file, 'w') as f:
            json.dump({
                'analyzed_at': datetime.now().isoformat(),
                'model': self.model,
                'project_id': self.project_id,
                'location': self.location,
                'result_count': len(results),
                'results': results
            }, f, indent=2)

        print(f"\n✓ Results saved to: {output_file}")


def main():
    """CLI entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Analyze with Google Gemini')
    parser.add_argument('--input', help='Input JSON file with articles')
    parser.add_argument('--limit', type=int, help='Limit number of articles')
    parser.add_argument('--project-id', help='GCP project ID')
    parser.add_argument('--location', default='us-east5', help='GCP location')
    parser.add_argument('--model', default='gemini-1.5-pro', help='Gemini model')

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
    analyzer = CloudAIMarketAnalyzerGemini(
        model=args.model,
        project_id=args.project_id,
        location=args.location
    )

    results = analyzer.analyze_batch(articles, limit=args.limit)

    print(f"\n✓ Analysis complete.")


if __name__ == "__main__":
    main()
