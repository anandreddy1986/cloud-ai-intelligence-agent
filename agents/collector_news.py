#!/usr/bin/env python3
"""
News Collection Agent
Tracks cloud AI news, announcements, and market movements using NewsAPI.
"""

import os
import json
import requests
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import yaml


class NewsCollector:
    """Collects cloud AI news from multiple sources."""

    def __init__(
        self,
        config_path: str = "config/vendors.yaml",
        api_key: Optional[str] = None
    ):
        """
        Initialize news collector.

        Args:
            config_path: Path to vendors configuration
            api_key: NewsAPI key (or set NEWSAPI_KEY env var)
        """
        self.api_key = api_key or os.getenv("NEWSAPI_KEY")

        # Load vendor configurations
        with open(config_path) as f:
            self.vendors = yaml.safe_load(f)

        self.newsapi_url = "https://newsapi.org/v2/everything"

    def _build_search_query(self) -> str:
        """Build search query from all vendor keywords."""
        all_keywords = []

        for category in self.vendors.values():
            for vendor_id, vendor_data in category.items():
                keywords = vendor_data.get('keywords', [])
                all_keywords.extend(keywords[:3])  # Top 3 keywords per vendor

        # Create OR query
        query = " OR ".join([f'"{kw}"' for kw in all_keywords[:30]])  # Limit to 30 terms
        return query

    def collect(
        self,
        days: int = 7,
        language: str = "en",
        sort_by: str = "publishedAt"
    ) -> List[Dict]:
        """
        Collect news from the past N days.

        Args:
            days: Number of days to look back
            language: Language code (default: en)
            sort_by: Sort method (publishedAt, relevancy, popularity)

        Returns:
            List of news articles with metadata
        """
        print(f"\n{'='*60}")
        print(f"NEWS COLLECTOR: Tracking Cloud AI News")
        print(f"{'='*60}")

        if not self.api_key:
            print("⚠️  WARNING: NEWSAPI_KEY not set")
            print("   Get free key from: https://newsapi.org/register")
            print("   Set via: export NEWSAPI_KEY='your-key'")
            print("\n   Using mock data for now...")
            return self._get_mock_data(days)

        # Calculate date range
        to_date = datetime.now()
        from_date = to_date - timedelta(days=days)

        query = self._build_search_query()

        print(f"\nSearch Query: {query[:100]}...")
        print(f"Date Range: {from_date.strftime('%Y-%m-%d')} to {to_date.strftime('%Y-%m-%d')}")

        # NewsAPI parameters
        params = {
            'apiKey': self.api_key,
            'q': query,
            'from': from_date.strftime('%Y-%m-%d'),
            'to': to_date.strftime('%Y-%m-%d'),
            'language': language,
            'sortBy': sort_by,
            'pageSize': 100  # Max per request
        }

        try:
            print("\nFetching from NewsAPI...")
            response = requests.get(self.newsapi_url, params=params, timeout=30)
            response.raise_for_status()

            data = response.json()

            if data['status'] != 'ok':
                print(f"✗ NewsAPI error: {data.get('message', 'Unknown error')}")
                return []

            articles = data.get('articles', [])
            print(f"✓ Found {len(articles)} articles")

            # Process and categorize articles
            processed = []
            for article in articles:
                processed_article = self._process_article(article)
                if processed_article:
                    processed.append(processed_article)

            print(f"✓ Processed {len(processed)} relevant articles")

            # Save raw data
            self._save_data(processed)

            return processed

        except requests.exceptions.RequestException as e:
            print(f"✗ Error fetching news: {e}")
            return []

    def _process_article(self, article: Dict) -> Optional[Dict]:
        """Process and categorize a single article."""
        # Extract relevant fields
        processed = {
            'title': article.get('title', ''),
            'description': article.get('description', ''),
            'content': article.get('content', ''),
            'url': article.get('url', ''),
            'source': article.get('source', {}).get('name', 'Unknown'),
            'published_at': article.get('publishedAt', ''),
            'author': article.get('author', ''),
            'vendor': self._identify_vendor(article),
            'signal_type': self._identify_signal_type(article),
            'collected_at': datetime.now().isoformat()
        }

        # Filter out articles without useful content
        if not processed['title'] or len(processed['title']) < 10:
            return None

        return processed

    def _identify_vendor(self, article: Dict) -> str:
        """Identify which vendor this article is about."""
        text = f"{article.get('title', '')} {article.get('description', '')}".lower()

        # Check against vendor keywords
        vendor_matches = []

        for category in self.vendors.values():
            for vendor_id, vendor_data in category.items():
                keywords = vendor_data.get('keywords', [])
                for keyword in keywords:
                    if keyword.lower() in text:
                        vendor_matches.append(vendor_id)
                        break

        # Return first match or 'unknown'
        return vendor_matches[0] if vendor_matches else 'unknown'

    def _identify_signal_type(self, article: Dict) -> str:
        """Identify the type of market signal."""
        text = f"{article.get('title', '')} {article.get('description', '')}".lower()

        # Signal type keywords
        signals = {
            'product_launch': ['launch', 'announce', 'introducing', 'released', 'available'],
            'funding': ['funding', 'raised', 'series', 'investment', 'valuation'],
            'partnership': ['partner', 'collaboration', 'agreement', 'joint'],
            'acquisition': ['acquire', 'acquisition', 'merger', 'acquired'],
            'pricing': ['price', 'pricing', 'cost', 'discount', 'free tier'],
            'feature_update': ['update', 'feature', 'improvement', 'enhancement'],
            'leadership': ['ceo', 'hired', 'appointed', 'executive', 'founder']
        }

        for signal_type, keywords in signals.items():
            if any(kw in text for kw in keywords):
                return signal_type

        return 'general_news'

    def _save_data(self, articles: List[Dict]):
        """Save collected articles to data directory."""
        today = datetime.now().strftime("%Y-%m-%d")
        data_dir = Path("data/raw") / today
        data_dir.mkdir(parents=True, exist_ok=True)

        output_file = data_dir / "news_articles.json"

        with open(output_file, 'w') as f:
            json.dump({
                'collected_at': datetime.now().isoformat(),
                'article_count': len(articles),
                'articles': articles
            }, f, indent=2)

        print(f"\n✓ Saved to: {output_file}")

    def _get_mock_data(self, days: int) -> List[Dict]:
        """Return mock data when API key is not available."""
        mock_articles = [
            {
                'title': 'Google Announces Gemini 1.5 Pro Updates in Vertex AI',
                'description': 'Google Cloud expands Vertex AI capabilities with enhanced Gemini models and new enterprise features.',
                'content': 'Google Cloud announced major updates to Vertex AI...',
                'url': 'https://example.com/article1',
                'source': 'TechCrunch',
                'published_at': (datetime.now() - timedelta(days=2)).isoformat(),
                'author': 'Tech Reporter',
                'vendor': 'google_vertex_ai',
                'signal_type': 'product_launch',
                'collected_at': datetime.now().isoformat()
            },
            {
                'title': 'AWS Bedrock Adds Claude Opus 4.7 with Extended Context',
                'description': 'Amazon Web Services expands Bedrock model catalog with latest Claude model from Anthropic.',
                'content': 'AWS Bedrock now supports Claude Opus 4.7...',
                'url': 'https://example.com/article2',
                'source': 'AWS Blog',
                'published_at': (datetime.now() - timedelta(days=4)).isoformat(),
                'author': 'AWS Team',
                'vendor': 'aws_bedrock',
                'signal_type': 'feature_update',
                'collected_at': datetime.now().isoformat()
            },
            {
                'title': 'LangChain Raises $25M Series B for Enterprise AI Platform',
                'description': 'LangChain announces new funding round to accelerate enterprise agentic workflow development.',
                'content': 'LangChain today announced a $25M Series B...',
                'url': 'https://example.com/article3',
                'source': 'VentureBeat',
                'published_at': (datetime.now() - timedelta(days=1)).isoformat(),
                'author': 'Finance Reporter',
                'vendor': 'langchain',
                'signal_type': 'funding',
                'collected_at': datetime.now().isoformat()
            }
        ]

        print(f"✓ Using {len(mock_articles)} mock articles for testing")
        self._save_data(mock_articles)

        return mock_articles


def main():
    """CLI entry point for testing."""
    import argparse

    parser = argparse.ArgumentParser(description='Collect cloud AI news')
    parser.add_argument('--days', type=int, default=7, help='Days to look back')
    parser.add_argument('--api-key', help='NewsAPI key (or set NEWSAPI_KEY env var)')

    args = parser.parse_args()

    collector = NewsCollector(api_key=args.api_key)
    articles = collector.collect(days=args.days)

    print(f"\n{'='*60}")
    print(f"COLLECTION COMPLETE")
    print(f"{'='*60}")
    print(f"Total articles: {len(articles)}")

    # Show vendor breakdown
    vendor_counts = {}
    for article in articles:
        vendor = article['vendor']
        vendor_counts[vendor] = vendor_counts.get(vendor, 0) + 1

    print("\nBy Vendor:")
    for vendor, count in sorted(vendor_counts.items(), key=lambda x: -x[1]):
        print(f"  {vendor}: {count}")


if __name__ == "__main__":
    main()
