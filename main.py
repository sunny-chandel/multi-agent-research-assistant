"""
Multi-Agent Research Assistant - CLI Interface
"""

import argparse
import os
from dotenv import load_dotenv

from src.orchestrator import ResearchOrchestrator

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="Multi-Agent Research Assistant CLI"
    )
    parser.add_argument(
        "--query",
        type=str,
        required=True,
        help="Research query to investigate"
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4",
        help="LLM model to use"
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=5,
        help="Maximum number of search results"
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    args = parser.parse_args()

    # Check for API keys
    if not os.getenv("OPENAI_API_KEY"):
        print("Error: OPENAI_API_KEY not set")
        return

    if not os.getenv("TAVILY_API_KEY"):
        print("Error: TAVILY_API_KEY not set")
        return

    print("=" * 60)
    print("🔬 Multi-Agent Research Assistant")
    print("=" * 60)
    print(f"\n📋 Query: {args.query}")
    print("-" * 60)

    # Initialize orchestrator
    print("\n[1/4] Initializing agents...")
    orchestrator = ResearchOrchestrator(
        model_name=args.model,
        max_search_results=args.max_results,
        verbose=args.verbose
    )

    # Run research
    print("[2/4] Web Search Agent searching...")
    print("[3/4] Document Agent analyzing...")
    print("[4/4] Summarizer Agent synthesizing...")
    print("-" * 60)

    result = orchestrator.research(args.query)

    # Display results
    print("\n" + "=" * 60)
    print("📝 RESEARCH REPORT")
    print("=" * 60)

    print("\n📋 Summary:")
    print(result.summary)

    if result.key_findings:
        print("\n🔑 Key Findings:")
        for i, finding in enumerate(result.key_findings, 1):
            print(f"  {i}. {finding}")

    if result.sources:
        print("\n📚 Sources:")
        for source in result.sources:
            print(f"  - [{source.get('title', 'Unknown')}]")
            print(f"    {source.get('url', '')}")

    print("\n" + "=" * 60)
    print("Research complete!")


if __name__ == "__main__":
    main()
