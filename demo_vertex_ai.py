#!/usr/bin/env python3
"""
Demo: Google Vertex AI Strategic Analysis
Demonstrates the full pipeline with focus on Vertex AI positioning.
"""

import json
import os
from datetime import datetime
from pathlib import Path

# Add project root to path
import sys
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))


def create_vertex_ai_focused_articles():
    """Create demo articles focused on Google Vertex AI and competitors."""

    articles = [
        {
            'title': 'Google Cloud Expands Vertex AI with Gemini 1.5 Pro and Agent Builder',
            'description': 'Google Cloud announces major updates to Vertex AI platform, adding Gemini 1.5 Pro model with 1M token context window and new Agent Builder tool for creating multi-turn conversational AI agents.',
            'content': '''Google Cloud today announced significant expansions to its Vertex AI platform, adding support for Gemini 1.5 Pro with breakthrough 1 million token context window and introducing Vertex AI Agent Builder for enterprise agentic workflows.

The updates address enterprise concerns about MLOps complexity and model fragmentation. Vertex AI now provides:

- Gemini 1.5 Pro in Model Garden with extended context capabilities
- Vertex AI Agent Builder with multi-turn conversation support
- Enhanced Vertex AI Workbench for data scientists
- Improved model monitoring and governance tools
- Integration with BigQuery for seamless data pipelines

"Enterprises struggle with the gap between experimenting with AI models and deploying them at scale," said Thomas Kurian, CEO of Google Cloud. "Vertex AI bridges that gap with enterprise-grade MLOps."

The platform competes directly with AWS Bedrock and Azure AI Studio, but Google emphasizes its differentiation through custom model training capabilities and deep integration with Google Cloud's data analytics stack.

Pricing remains competitive with other hyperscalers, with pay-per-use model pricing and volume discounts for enterprise customers. Google also announced a 20% price reduction on Vertex AI Training for batch workloads.''',
            'url': 'https://cloud.google.com/blog/vertex-ai-updates-2026',
            'source': 'Google Cloud Blog',
            'published_at': (datetime.now()).isoformat(),
            'author': 'Google Cloud Team',
            'vendor': 'google_vertex_ai',
            'signal_type': 'product_launch',
            'collected_at': datetime.now().isoformat()
        },
        {
            'title': 'AWS Bedrock Adds Claude Opus 4.7 and Expands Foundation Model Catalog',
            'description': 'Amazon Web Services expands Bedrock with latest Claude model from Anthropic and adds new models from Cohere, Meta, and Stability AI.',
            'content': '''AWS announced the addition of Claude Opus 4.7 to Amazon Bedrock, alongside expanded support for Cohere Command R+, Meta Llama 3.1, and Stability AI models.

Bedrock's strategy focuses on providing the widest selection of foundation models through a single API, contrasting with Google's emphasis on custom model training. AWS emphasizes:

- 30+ foundation models from leading AI companies
- Serverless deployment with automatic scaling
- Built-in guardrails for responsible AI
- Integration with Amazon SageMaker for fine-tuning
- AWS PrivateLink for secure model access

"Customers want choice," said Adam Selipsky, CEO of AWS. "Bedrock provides access to the best models without vendor lock-in."

Unlike Vertex AI's focus on MLOps and custom training, Bedrock positions itself as the fastest path to production for enterprises that want to consume pre-trained models.

Pricing is competitive, with per-token billing and commitment discounts. AWS claims 40% lower latency than competing platforms for inference workloads.''',
            'url': 'https://aws.amazon.com/blogs/bedrock-updates',
            'source': 'AWS Blog',
            'published_at': (datetime.now()).isoformat(),
            'author': 'AWS Team',
            'vendor': 'aws_bedrock',
            'signal_type': 'feature_update',
            'collected_at': datetime.now().isoformat()
        },
        {
            'title': 'Microsoft Azure AI Studio Integrates GPT-4 Turbo and Copilot Studio',
            'description': 'Microsoft unifies Azure OpenAI Service with new AI Studio platform, adding GPT-4 Turbo and low-code Copilot Studio for enterprise AI applications.',
            'content': '''Microsoft announced Azure AI Studio, a unified platform that combines Azure OpenAI Service, Azure Machine Learning, and the new Copilot Studio for building enterprise AI applications.

The announcement signals Microsoft's strategy to leverage its OpenAI partnership while providing enterprise governance and integration with Microsoft 365, Dynamics, and Power Platform.

Key capabilities include:

- GPT-4 Turbo with 128K context window
- Copilot Studio for low-code AI application development
- Integration with Microsoft 365 Copilot
- Azure Content Safety for responsible AI
- Deployment across Azure regions globally

"Azure AI Studio brings together the best of Microsoft's AI investments with the governance enterprises require," said Satya Nadella, CEO of Microsoft.

Unlike Google's custom model focus or AWS's model variety approach, Microsoft differentiates through tight integration with its productivity suite and emphasis on low-code development through Copilot Studio.

Pricing includes Azure OpenAI Service charges plus Copilot Studio licensing for enterprise deployments.''',
            'url': 'https://azure.microsoft.com/blog/ai-studio-announcement',
            'source': 'Microsoft Azure Blog',
            'published_at': (datetime.now()).isoformat(),
            'author': 'Microsoft Team',
            'vendor': 'azure_ai_studio',
            'signal_type': 'product_launch',
            'collected_at': datetime.now().isoformat()
        },
        {
            'title': 'OpenAI Launches Enterprise API with Fine-Tuning and Private Deployments',
            'description': 'OpenAI expands enterprise offerings with dedicated capacity, custom model fine-tuning, and enhanced security features.',
            'content': '''OpenAI announced its Enterprise API tier, addressing enterprise concerns about data privacy, model customization, and deployment control.

The new offering includes:

- Dedicated capacity with guaranteed throughput
- Custom model fine-tuning with enterprise data
- Private model deployments (data never used for training)
- Enhanced security and compliance certifications
- Priority support and SLAs

"Enterprises need more than just API access," said Sam Altman, CEO of OpenAI. "They need control, customization, and compliance guarantees."

This positions OpenAI in more direct competition with hyperscaler platforms like Vertex AI, Bedrock, and Azure AI Studio, which have traditionally emphasized enterprise features.

However, OpenAI remains cloud-agnostic, partnering with Microsoft Azure for infrastructure while maintaining flexibility for multi-cloud deployments.

Pricing starts at $2M annually for dedicated capacity, targeting large enterprises with significant AI deployment needs.''',
            'url': 'https://openai.com/blog/enterprise-api',
            'source': 'OpenAI Blog',
            'published_at': (datetime.now()).isoformat(),
            'author': 'OpenAI Team',
            'vendor': 'openai',
            'signal_type': 'product_launch',
            'collected_at': datetime.now().isoformat()
        },
        {
            'title': 'Anthropic Expands Claude Availability to Google Cloud and AWS Marketplaces',
            'description': 'Anthropic makes Claude models available through both AWS Bedrock and Google Vertex AI, pursuing multi-cloud strategy.',
            'content': '''Anthropic announced expanded availability of Claude models (Opus, Sonnet, Haiku) through both AWS Bedrock and Google Cloud Vertex AI marketplaces, signaling a deliberate multi-cloud strategy.

The dual-platform approach allows enterprises to:

- Access Claude through their existing cloud provider
- Leverage cloud-native MLOps tools (Vertex AI, SageMaker)
- Maintain consistent Claude capabilities across clouds
- Choose based on broader infrastructure decisions

"We believe in meeting customers where they are," said Dario Amodei, CEO of Anthropic. "Claude should be accessible regardless of cloud preference."

This contrasts with OpenAI's tighter Azure integration and positions Anthropic as a Switzerland option for enterprises committed to multi-cloud strategies.

However, it also means Anthropic competes alongside other models in hyperscaler marketplaces rather than controlling the entire platform experience.

Pricing is consistent across both platforms, with regional variations based on cloud provider infrastructure costs.''',
            'url': 'https://anthropic.com/news/multi-cloud-availability',
            'source': 'Anthropic News',
            'published_at': (datetime.now()).isoformat(),
            'author': 'Anthropic Team',
            'vendor': 'anthropic',
            'signal_type': 'partnership',
            'collected_at': datetime.now().isoformat()
        }
    ]

    return articles


def save_demo_data(articles):
    """Save demo articles to data directory."""
    today = datetime.now().strftime("%Y-%m-%d")
    data_dir = Path("data/raw") / today
    data_dir.mkdir(parents=True, exist_ok=True)

    output_file = data_dir / "vertex_ai_demo.json"

    with open(output_file, 'w') as f:
        json.dump({
            'demo': 'Google Vertex AI Strategic Analysis',
            'collected_at': datetime.now().isoformat(),
            'article_count': len(articles),
            'articles': articles
        }, f, indent=2)

    print(f"✓ Demo data saved to: {output_file}")
    return output_file


def analyze_with_vertex_ai(articles):
    """Analyze articles using Vertex AI."""
    from agents.analyzer_vertexai import CloudAIMarketAnalyzer

    print(f"\n{'='*70}")
    print(f"ANALYZING CLOUD AI MARKET POSITIONING")
    print(f"{'='*70}")

    analyzer = CloudAIMarketAnalyzer()
    results = analyzer.analyze_batch(articles)

    return results


def generate_strategic_report(results):
    """Generate strategic report from analysis results."""

    print(f"\n{'='*70}")
    print(f"STRATEGIC MARKET ANALYSIS REPORT")
    print(f"Google Vertex AI vs. Cloud AI Market")
    print(f"{'='*70}")

    # Separate by vendor
    by_vendor = {}
    for result in results:
        if 'error' in result:
            continue
        vendor = result.get('vendor', 'unknown')
        if vendor not in by_vendor:
            by_vendor[vendor] = []
        by_vendor[vendor].append(result)

    # Section 1: Google Vertex AI - Why It Exists
    print(f"\n{'='*70}")
    print(f"1. GOOGLE VERTEX AI: STRATEGIC POSITIONING")
    print(f"{'='*70}")

    if 'google_vertex_ai' in by_vendor:
        vertex_analysis = by_vendor['google_vertex_ai'][0]

        print(f"\n📊 Market Gap Addressed:")
        print(f"   {vertex_analysis.get('strategic_analysis', 'N/A')}")

        print(f"\n🎯 Type: {vertex_analysis.get('type', 'N/A').replace('_', ' ').title()}")
        print(f"🔥 Significance: {vertex_analysis.get('significance', 'N/A').title()}")
        print(f"💼 Impact: {vertex_analysis.get('market_impact', 'N/A').replace('_', ' ').title()}")

        print(f"\n🔍 Key Technical Capabilities:")
        for point in vertex_analysis.get('key_technical_points', []):
            print(f"   • {point}")

        print(f"\n💡 Enterprise Implications:")
        print(f"   {vertex_analysis.get('enterprise_implications', 'N/A')}")

        print(f"\n🎤 LinkedIn Insight:")
        print(f"   \"{vertex_analysis.get('linkedin_insight', 'N/A')}\"")

    # Section 2: Competitive Landscape
    print(f"\n{'='*70}")
    print(f"2. COMPETITIVE LANDSCAPE")
    print(f"{'='*70}")

    vendors = ['aws_bedrock', 'azure_ai_studio', 'openai', 'anthropic']
    vendor_names = {
        'aws_bedrock': 'AWS Bedrock',
        'azure_ai_studio': 'Azure AI Studio',
        'openai': 'OpenAI Enterprise',
        'anthropic': 'Anthropic Claude'
    }

    print(f"\n{'Vendor':<25} {'Strategy':<30} {'Significance':<15}")
    print(f"{'-'*70}")

    for vendor in vendors:
        if vendor in by_vendor:
            analysis = by_vendor[vendor][0]
            strategy = analysis.get('strategic_analysis', 'N/A')[:50] + '...'
            sig = analysis.get('significance', 'N/A').title()
            print(f"{vendor_names[vendor]:<25} {strategy:<30} {sig:<15}")

    # Section 3: Strategic Implications Matrix
    print(f"\n{'='*70}")
    print(f"3. VENDOR STRATEGY COMPARISON")
    print(f"{'='*70}")

    print(f"\n📈 Competitive Positioning:\n")

    for vendor in ['google_vertex_ai'] + vendors:
        if vendor in by_vendor:
            analysis = by_vendor[vendor][0]
            comp_impl = analysis.get('competitive_implications', 'N/A')

            print(f"{vendor_names.get(vendor, vendor.replace('_', ' ').title())}:")
            print(f"  {comp_impl}")
            print()

    # Section 4: Market Insights
    print(f"\n{'='*70}")
    print(f"4. KEY MARKET INSIGHTS")
    print(f"{'='*70}")

    print(f"\n💡 LinkedIn-Ready Insights:\n")

    for vendor in by_vendor:
        for analysis in by_vendor[vendor]:
            insight = analysis.get('linkedin_insight', '')
            if insight:
                print(f"• {insight}\n")

    # Section 5: Significance Summary
    print(f"\n{'='*70}")
    print(f"5. SIGNIFICANCE ANALYSIS")
    print(f"{'='*70}")

    significance_counts = {}
    for result in results:
        if 'error' not in result:
            sig = result.get('significance', 'unknown')
            significance_counts[sig] = significance_counts.get(sig, 0) + 1

    print(f"\nMarket Activity Breakdown:")
    for sig in ['game_changer', 'major', 'moderate', 'minor']:
        count = significance_counts.get(sig, 0)
        if count > 0:
            bar = '█' * count
            print(f"  {sig.title():<15} {bar} ({count})")

    # Section 6: Recommendations
    print(f"\n{'='*70}")
    print(f"6. STRATEGIC RECOMMENDATIONS FOR ENTERPRISES")
    print(f"{'='*70}")

    print(f"""
📋 Decision Framework:

Choose GOOGLE VERTEX AI if:
  ✓ Already on GCP (cost optimization)
  ✓ Need custom model training (not just inference)
  ✓ Require strong MLOps and data governance
  ✓ Have data science teams building proprietary models
  ✓ Integration with BigQuery is critical

Choose AWS BEDROCK if:
  ✓ Want maximum model variety and choice
  ✓ Need fastest time to production with pre-trained models
  ✓ Already on AWS (infrastructure alignment)
  ✓ Prefer serverless, consumption-based approach
  ✓ Require multi-model strategy

Choose AZURE AI STUDIO if:
  ✓ Microsoft 365/Dynamics shop
  ✓ Need low-code AI development (Copilot Studio)
  ✓ Tight integration with productivity tools required
  ✓ OpenAI partnership guarantees matter
  ✓ Enterprise compliance already on Azure

Choose OPENAI DIRECT if:
  ✓ Need cutting-edge GPT models first
  ✓ Cloud-agnostic strategy
  ✓ Budget for dedicated capacity ($2M+)
  ✓ Want direct relationship with model provider

Choose ANTHROPIC (MULTI-CLOUD) if:
  ✓ Prefer multi-cloud flexibility
  ✓ Constitutional AI alignment matters
  ✓ Need strong reasoning capabilities (Claude Opus)
  ✓ Want to avoid single cloud vendor lock-in
""")

    # Section 7: Summary
    print(f"\n{'='*70}")
    print(f"7. EXECUTIVE SUMMARY")
    print(f"{'='*70}")

    print(f"""
🎯 Market Dynamics:

The cloud AI market is fragmenting into three distinct strategies:

1. **Google (Vertex AI)**: "Build Your Own AI"
   - Focus: MLOps maturity, custom model training
   - Bet: Enterprises will prioritize control over convenience

2. **AWS (Bedrock)**: "Consume AI Fast"
   - Focus: Maximum model variety, serverless simplicity
   - Bet: Enterprises want choice and speed to production

3. **Microsoft (Azure AI Studio)**: "Microsoft Ecosystem AI"
   - Focus: Productivity integration, low-code development
   - Bet: Enterprises will embed AI in existing workflows

Meanwhile, OpenAI and Anthropic are pursuing hybrid strategies:
- OpenAI: Premium direct access + Azure partnership
- Anthropic: Multi-cloud availability (AWS + GCP)

🔮 Strategic Implication:

No single winner. Enterprise choice depends on:
- Existing cloud commitments
- Build vs. buy philosophy
- Data science team maturity
- Compliance requirements
- Total cost of AI ownership

For YOUR next role (Enterprise Cloud AI Provider):
  → Understanding these strategic differentiators is critical
  → Vendor-neutral positioning = competitive advantage
  → Focus on "fit for purpose" over "best in class"
""")

    print(f"\n{'='*70}")
    print(f"DEMO COMPLETE")
    print(f"{'='*70}")


def main():
    """Run the demo."""
    print(f"\n{'='*70}")
    print(f"DEMO: GOOGLE VERTEX AI STRATEGIC ANALYSIS")
    print(f"{'='*70}")
    print(f"\nThis demo will:")
    print(f"  1. Create focused articles about Vertex AI and competitors")
    print(f"  2. Analyze with Claude via YOUR Vertex AI setup")
    print(f"  3. Generate strategic market report")
    print(f"\nUsing your existing configuration:")
    print(f"  - Project: {os.getenv('ANTHROPIC_VERTEX_PROJECT_ID', 'NOT SET')}")
    print(f"  - Region: {os.getenv('GOOGLE_CLOUD_REGION', 'us-east5')}")
    print(f"  - Model: claude-sonnet-4-6@20250514")

    # Load environment
    env_file = Path(".env")
    if env_file.exists():
        print(f"\n✓ Loading .env configuration...")
        with open(env_file) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    key = key.replace('export ', '').strip()
                    value = value.strip().strip('"').strip("'")
                    os.environ[key] = value

    # Create demo articles
    print(f"\n{'='*70}")
    print(f"STEP 1: Creating Demo Articles")
    print(f"{'='*70}")

    articles = create_vertex_ai_focused_articles()

    print(f"\n✓ Created {len(articles)} articles:")
    for i, article in enumerate(articles, 1):
        print(f"  {i}. {article['vendor'].replace('_', ' ').title()}: {article['title'][:60]}...")

    # Save data
    data_file = save_demo_data(articles)

    # Analyze
    print(f"\n{'='*70}")
    print(f"STEP 2: Analyzing with Vertex AI")
    print(f"{'='*70}")
    print(f"\nThis will make real API calls to Claude via Vertex AI")
    print(f"Estimated cost: ~$0.50-1.00\n")

    input("Press Enter to continue with analysis (or Ctrl+C to cancel)...")

    results = analyze_with_vertex_ai(articles)

    # Generate report
    print(f"\n{'='*70}")
    print(f"STEP 3: Generating Strategic Report")
    print(f"{'='*70}")

    generate_strategic_report(results)

    print(f"\n✅ Demo complete!")
    print(f"\nAnalysis results saved to:")
    print(f"  - data/processed/{datetime.now().strftime('%Y-%m-%d')}/analysis_results.json")
    print(f"\nReview the JSON file for complete analysis details.")


if __name__ == "__main__":
    main()
