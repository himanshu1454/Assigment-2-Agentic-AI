"""
main.py - Entry Point for the Autonomous Research Agent

Run this script to start the agent. It will:
1. Load your OpenAI API key from a .env file
2. Ask for a research topic
3. Run the autonomous research agent
4. Print the report and save it to report_output.md
"""

import os
import sys
from dotenv import load_dotenv
from agent import run_research


def main():
    # ── Load environment variables ──────────────────────────────────────
    load_dotenv()

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-api-key-here":
        print("=" * 60)
        print("ERROR: Please set your OPENAI_API_KEY.")
        print("1. Copy  .env.example  →  .env")
        print("2. Replace 'your-api-key-here' with your real API key.")
        print("=" * 60)
        sys.exit(1)

    # ── Get the research topic ──────────────────────────────────────────
    print("=" * 60)
    print("   🤖 AUTONOMOUS RESEARCH AGENT (LangChain)")
    print("=" * 60)
    topic = input(
        "\nEnter research topic (default: 'Impact of AI in Healthcare'): "
    ).strip()

    if not topic:
        topic = "Impact of AI in Healthcare"

    print(f"\n🔍 Researching: {topic}")
    print("-" * 60)

    # ── Run the research agent ──────────────────────────────────────────
    try:
        report = run_research(topic, verbose=True)
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        sys.exit(1)

    # ── Display the report ──────────────────────────────────────────────
    print("\n" + "=" * 60)
    print("   📄 FINAL RESEARCH REPORT")
    print("=" * 60)
    print(report)

    # ── Save the report to a file ───────────────────────────────────────
    output_file = "report_output.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)

    print(f"\n✅ Report saved to: {output_file}")
    print("=" * 60)


if __name__ == "__main__":
    main()
