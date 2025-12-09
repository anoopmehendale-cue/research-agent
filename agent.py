#!/usr/bin/env python3
"""
Minimal Research Agent - Uses web search to answer questions
"""

import sys
import os
from ddgs import DDGS


MAX_TOOL_CALLS = 3


def web_search(query: str, max_results: int = 5) -> list[dict]:
    """Perform web search using DuckDuckGo"""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            return results
    except Exception as e:
        print(f"Search error: {e}", file=sys.stderr)
        return []


def research_agent(question: str) -> str:
    """
    Research agent that uses web search to answer questions.
    Limited to MAX_TOOL_CALLS searches.
    """
    print(f"🔍 Researching: {question}\n", file=sys.stderr)

    all_sources = []
    search_count = 0

    # Initial search
    search_count += 1
    print(f"[{search_count}/{MAX_TOOL_CALLS}] Searching for: {question}", file=sys.stderr)
    results = web_search(question, max_results=5)
    all_sources.extend(results)

    # Optional: Do follow-up searches based on initial results
    # For now, we'll do a broader search if we got results
    if results and search_count < MAX_TOOL_CALLS:
        search_count += 1
        follow_up = f"{question} explained"
        print(f"[{search_count}/{MAX_TOOL_CALLS}] Follow-up search: {follow_up}", file=sys.stderr)
        follow_up_results = web_search(follow_up, max_results=3)
        all_sources.extend(follow_up_results)

    # Optional: Search for risks/concerns if we have room
    if search_count < MAX_TOOL_CALLS:
        search_count += 1
        risks_query = f"{question} risks challenges concerns"
        print(f"[{search_count}/{MAX_TOOL_CALLS}] Searching risks: {risks_query}", file=sys.stderr)
        risk_results = web_search(risks_query, max_results=3)
        all_sources.extend(risk_results)

    print(f"\n✅ Completed {search_count} searches\n", file=sys.stderr)

    # Generate markdown report
    return generate_report(question, all_sources)


def generate_report(question: str, sources: list[dict]) -> str:
    """Generate markdown report from search results"""

    if not sources:
        return f"# Research Report\n\nNo results found for: {question}"

    # Extract information
    snippets = [s.get('body', '') for s in sources if s.get('body')]
    urls = [(s.get('title', 'Source'), s.get('href', '')) for s in sources if s.get('href')]

    # Build markdown report
    report = f"# Research Report: {question}\n\n"

    # Summary
    report += "## Summary\n\n"
    report += f"Based on {len(sources)} search results, here's what was found:\n\n"
    if snippets:
        top_snippets = snippets[:3]
        for i, snippet in enumerate(top_snippets, 1):
            snippet_preview = snippet[:200] + "..." if len(snippet) > 200 else snippet
            report += f"{i}. {snippet_preview}\n\n"

    # Key Points
    report += "## Key Points\n\n"
    if snippets:
        for i, snippet in enumerate(snippets[:5], 1):
            first_sentence = snippet.split('.')[0] + '.' if '.' in snippet else snippet[:150]
            report += f"- {first_sentence}\n"
    else:
        report += "- No key points extracted\n"

    report += "\n"

    # Risks
    report += "## Risks & Considerations\n\n"
    risk_keywords = ['risk', 'challenge', 'concern', 'problem', 'issue', 'drawback', 'limitation']
    risk_snippets = [s for s in snippets if any(keyword in s.lower() for keyword in risk_keywords)]

    if risk_snippets:
        for i, snippet in enumerate(risk_snippets[:3], 1):
            risk_preview = snippet[:200] + "..." if len(snippet) > 200 else snippet
            report += f"- {risk_preview}\n\n"
    else:
        report += "- No specific risks identified in search results\n"
        report += "- Further research may be needed for comprehensive risk assessment\n"

    report += "\n"

    # Sources
    report += "## Sources\n\n"
    unique_urls = []
    seen = set()
    for title, url in urls:
        if url not in seen:
            seen.add(url)
            unique_urls.append((title, url))

    for i, (title, url) in enumerate(unique_urls[:10], 1):
        report += f"{i}. [{title}]({url})\n"

    report += "\n---\n"
    report += f"*Report generated from {len(sources)} search results*\n"

    return report


def main():
    """CLI entry point"""
    if len(sys.argv) < 2:
        print("Usage: python agent.py \"your question\"")
        sys.exit(1)

    question = " ".join(sys.argv[1:])
    report = research_agent(question)
    print(report)


if __name__ == "__main__":
    main()
