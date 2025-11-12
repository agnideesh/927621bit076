#!/usr/bin/env python3
"""
Demo script showing the Deep Research Agent architecture
This demonstrates the structure without requiring API keys
"""

from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()

def show_demo():
    """Display a demo of how the research agent works"""

    # Header
    console.print(Panel.fit(
        "[bold cyan]Deep Research Agent - Demo Mode[/bold cyan]\n"
        "[dim]Architecture and Features Demonstration[/dim]\n"
        "[green]No API keys required for this demo[/green]",
        border_style="cyan"
    ))

    # Show architecture
    console.print("\n[bold yellow]📊 System Architecture:[/bold yellow]\n")

    architecture = """
## Components

1. **DeepResearchAgent** (Main Orchestrator)
   - Integrates Gemini 2.5 Flash LLM
   - Implements ReAct agent pattern
   - Manages research workflow

2. **SearXNGSearchTool** (Web Search)
   - Meta-search across 244+ search engines
   - Free and unlimited searches
   - No API keys or tracking

3. **FactVerifier** (Hallucination Prevention)
   - Verifies claims against evidence
   - Cross-references sources
   - Detects hallucination patterns

## ReAct Agent Flow

```
User Query → "What are hallucination reduction techniques?"
    ↓
Thought: "I need to search for information about this"
    ↓
Action: web_search("hallucination reduction LLM")
    ↓
Observation: [Search results with multiple sources]
    ↓
Thought: "I should verify this information"
    ↓
Action: verify_facts("RAG reduces hallucinations")
    ↓
Observation: [Verification confirms with 95% confidence]
    ↓
Thought: "I have enough verified information"
    ↓
Final Answer: [Comprehensive response with sources]
```

## Hallucination Reduction Techniques

1. **RAG (Retrieval-Augmented Generation)**
   - Grounds answers in real search results
   - Never generates without evidence

2. **Multi-Source Verification**
   - Cross-references multiple sources
   - Identifies contradictions

3. **Low Temperature (0.3)**
   - More deterministic outputs
   - Less creative hallucination

4. **Source Attribution**
   - Always includes URLs
   - Full transparency

5. **Uncertainty Expression**
   - Explicitly states unknowns
   - Never makes up facts
"""

    console.print(Markdown(architecture))

    # Show example interaction
    console.print("\n[bold yellow]💬 Example Interaction:[/bold yellow]\n")

    example = """
**User:** What is LangChain?

**Agent Thought:** I need to search for information about LangChain

**Agent Action:** web_search("LangChain Python framework")

**Observation:** [Search returns 10 results with descriptions]

**Agent Thought:** I have good information, let me compile the answer

**Final Answer:**
LangChain is an open-source framework for building applications powered by
Large Language Models (LLMs). It provides tools for:

- Building agents with reasoning capabilities
- Integrating with various LLMs (OpenAI, Anthropic, Google, etc.)
- Creating chains of operations
- Managing memory and context
- Working with external tools and APIs

**Sources:**
- https://python.langchain.com/ - Official LangChain documentation
- https://github.com/langchain-ai/langchain - GitHub repository
- [Additional sources from search results]

**Verification Status:** ✓ Verified against 5+ sources
**Hallucination Risk:** LOW (Grounded in search results)
"""

    console.print(Panel(example, title="[bold green]Agent Response[/bold green]", border_style="green"))

    # Show features
    console.print("\n[bold yellow]✨ Key Features:[/bold yellow]\n")

    features = """
✅ **No Rate Limits** - Use SearXNG for unlimited searches
✅ **No Tracking** - Complete privacy, no data collection
✅ **Multi-Engine** - Searches Google, Bing, DuckDuckGo, and 241+ more
✅ **Source Attribution** - Always cites sources with URLs
✅ **Fact Verification** - Built-in verification system
✅ **Hallucination Detection** - Monitors for suspicious patterns
✅ **Beautiful Interface** - Rich terminal UI with colors
✅ **Interactive** - Ask multiple questions in one session
"""

    console.print(Markdown(features))

    # Show usage instructions
    console.print("\n[bold yellow]🚀 Getting Started:[/bold yellow]\n")

    usage = """
1. **Get Gemini API Key** (Free):
   - Visit: https://ai.google.dev/gemini-api/docs/api-key
   - Create API key (no credit card required)
   - Add to `.env` file

2. **Configure SearXNG**:
   ```bash
   cp .env.example .env
   # Edit .env with your API key
   ```

3. **Run the Agent**:
   ```bash
   python3 research_agent.py
   ```

4. **Enter Your Research Topic**:
   ```
   Research Topic » What are the latest AI breakthroughs?
   ```

5. **Get Comprehensive Results**:
   - The agent searches multiple sources
   - Verifies information
   - Provides sourced answers
"""

    console.print(Markdown(usage))

    # Show files
    console.print("\n[bold yellow]📁 Project Files:[/bold yellow]\n")

    files_info = """
- `research_agent.py` - Main agent application
- `searxng_search.py` - SearXNG search tool
- `verification.py` - Fact verification module
- `requirements.txt` - Python dependencies
- `.env.example` - Configuration template
- `README.md` - Complete documentation
- `demo.py` - This demo script
"""

    console.print(Markdown(files_info))

    # Footer
    console.print("\n" + "="*80)
    console.print(Panel.fit(
        "[bold green]Ready to use![/bold green]\n"
        "[cyan]Add your GEMINI_API_KEY to .env and run:[/cyan]\n"
        "[yellow]python3 research_agent.py[/yellow]",
        border_style="green"
    ))

if __name__ == "__main__":
    show_demo()
