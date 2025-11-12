#!/usr/bin/env python3
"""
Deep Research Agent using Gemini 2.5 Flash, LangChain, and SearXNG
Implements hallucination reduction techniques through RAG and verification
"""

import os
import sys
import json
from typing import List, Dict, Any
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

# LangChain imports
from langchain.agents import AgentExecutor, create_react_agent
from langchain.prompts import PromptTemplate
from langchain.tools import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory

# Import custom modules
from searxng_search import SearXNGSearchTool
from verification import FactVerifier

# Initialize Rich console for beautiful output
console = Console()


class DeepResearchAgent:
    """
    Deep Research Agent that uses Gemini 2.5 Flash with hallucination reduction
    """

    def __init__(self, gemini_api_key: str, searxng_url: str):
        """Initialize the research agent with API keys and configurations"""
        self.gemini_api_key = gemini_api_key
        self.searxng_url = searxng_url

        # Initialize Gemini 2.5 Flash model
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash-preview-04-17",
            google_api_key=self.gemini_api_key,
            temperature=0.3,  # Lower temperature reduces hallucinations
            max_output_tokens=8096,
        )

        # Initialize search tool
        self.search_tool = SearXNGSearchTool(searxng_url)

        # Initialize fact verifier for hallucination reduction
        self.verifier = FactVerifier(self.llm)

        # Setup tools
        self.tools = self._setup_tools()

        # Setup agent
        self.agent = self._setup_agent()

    def _setup_tools(self) -> List[Tool]:
        """Setup tools for the agent"""
        return [
            Tool(
                name="web_search",
                func=self.search_tool.search,
                description=(
                    "Search the web using SearXNG meta-search engine. "
                    "Input should be a search query string. "
                    "Returns relevant search results with titles, URLs, and snippets. "
                    "Use this tool to find current information and facts."
                )
            ),
            Tool(
                name="deep_search",
                func=self.search_tool.deep_search,
                description=(
                    "Perform a comprehensive deep search on a topic. "
                    "Input should be a detailed research query. "
                    "Returns extensive results from multiple search categories. "
                    "Use this for thorough research requiring multiple sources."
                )
            ),
            Tool(
                name="verify_facts",
                func=self.verifier.verify,
                description=(
                    "Verify factual claims against search results. "
                    "Input should be a claim or statement to verify. "
                    "Returns verification result with confidence score. "
                    "Use this to reduce hallucinations and ensure accuracy."
                )
            ),
        ]

    def _setup_agent(self) -> AgentExecutor:
        """Setup the ReAct agent with hallucination reduction prompts"""

        # Custom prompt template with hallucination reduction instructions
        template = """You are a deep research assistant powered by Gemini 2.5 Flash.
Your primary goal is to provide accurate, well-researched information while avoiding hallucinations.

HALLUCINATION REDUCTION GUIDELINES:
1. ALWAYS base your answers on search results from the web_search or deep_search tools
2. NEVER make up information - if you don't find something, say so
3. Use the verify_facts tool to check important claims
4. Include source URLs in your responses for transparency
5. If information is uncertain, explicitly state the uncertainty
6. Use multiple search queries to cross-reference information
7. Distinguish between facts and interpretations

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: think about what you need to do (always search for information first)
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now have enough verified information to answer
Final Answer: the final answer to the original input question, with sources

Begin!

Question: {input}
Thought: {agent_scratchpad}"""

        prompt = PromptTemplate(
            template=template,
            input_variables=["input", "agent_scratchpad"],
            partial_variables={
                "tools": "\n".join([f"{tool.name}: {tool.description}" for tool in self.tools]),
                "tool_names": ", ".join([tool.name for tool in self.tools]),
            }
        )

        # Create ReAct agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=prompt
        )

        # Create agent executor with verbose output
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=10,
            handle_parsing_errors=True,
            return_intermediate_steps=True,
        )

        return agent_executor

    def research(self, topic: str) -> Dict[str, Any]:
        """
        Conduct deep research on a given topic

        Args:
            topic: The research topic

        Returns:
            Dictionary containing the research results and metadata
        """
        console.print(Panel.fit(
            f"[bold cyan]Starting Deep Research on:[/bold cyan]\n[yellow]{topic}[/yellow]",
            border_style="cyan"
        ))

        try:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
            ) as progress:
                task = progress.add_task("[cyan]Researching...", total=None)

                # Execute the agent
                result = self.agent.invoke({"input": topic})

                progress.update(task, completed=True)

            # Extract the final answer and intermediate steps
            final_answer = result.get("output", "No answer generated")
            intermediate_steps = result.get("intermediate_steps", [])

            # Display results
            self._display_results(final_answer, intermediate_steps)

            return {
                "topic": topic,
                "answer": final_answer,
                "intermediate_steps": intermediate_steps,
                "success": True
            }

        except Exception as e:
            console.print(f"[bold red]Error during research:[/bold red] {str(e)}")
            return {
                "topic": topic,
                "answer": None,
                "error": str(e),
                "success": False
            }

    def _display_results(self, answer: str, steps: List[tuple]):
        """Display research results in a formatted way"""

        # Display intermediate steps
        if steps:
            console.print("\n[bold green]Research Process:[/bold green]")
            for i, (action, observation) in enumerate(steps, 1):
                tool_name = action.tool
                tool_input = action.tool_input
                console.print(f"\n[bold cyan]Step {i}:[/bold cyan] Used [yellow]{tool_name}[/yellow]")
                console.print(f"[dim]Query: {tool_input}[/dim]")

        # Display final answer
        console.print("\n" + "="*80 + "\n")
        console.print(Panel(
            Markdown(answer),
            title="[bold green]Research Results[/bold green]",
            border_style="green",
            padding=(1, 2)
        ))
        console.print("\n" + "="*80 + "\n")


def main():
    """Main function to run the research agent"""

    # Load environment variables
    load_dotenv()

    # Display banner
    console.print(Panel.fit(
        "[bold cyan]Deep Research Agent[/bold cyan]\n"
        "[dim]Powered by Gemini 2.5 Flash, LangChain, and SearXNG[/dim]\n"
        "[green]Hallucination Reduction: RAG + Verification[/green]",
        border_style="cyan"
    ))

    # Get API credentials
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    searxng_url = os.getenv("SEARXNG_URL", "https://search.ononoki.org")

    if not gemini_api_key:
        console.print("[bold red]Error:[/bold red] GEMINI_API_KEY not found in environment variables")
        console.print("Please create a .env file with your Gemini API key")
        console.print("See .env.example for reference")
        sys.exit(1)

    # Initialize agent
    console.print(f"\n[cyan]Initializing agent with SearXNG: {searxng_url}[/cyan]\n")

    try:
        agent = DeepResearchAgent(gemini_api_key, searxng_url)
    except Exception as e:
        console.print(f"[bold red]Failed to initialize agent:[/bold red] {str(e)}")
        sys.exit(1)

    # Main interaction loop
    console.print("[bold]Enter your research topic (or 'quit' to exit):[/bold]\n")

    while True:
        try:
            topic = console.input("[bold cyan]Research Topic »[/bold cyan] ").strip()

            if not topic:
                console.print("[yellow]Please enter a topic[/yellow]")
                continue

            if topic.lower() in ['quit', 'exit', 'q']:
                console.print("\n[cyan]Thank you for using Deep Research Agent![/cyan]")
                break

            # Conduct research
            result = agent.research(topic)

            # Ask if user wants to continue
            console.print("\n[dim]Press Enter to research another topic, or type 'quit' to exit[/dim]")

        except KeyboardInterrupt:
            console.print("\n\n[cyan]Research interrupted. Goodbye![/cyan]")
            break
        except Exception as e:
            console.print(f"[bold red]Unexpected error:[/bold red] {str(e)}")
            console.print("[yellow]Please try again[/yellow]\n")


if __name__ == "__main__":
    main()
