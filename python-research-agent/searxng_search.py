"""
SearXNG Search Tool - Free, unlimited, undetected web search
Uses SearXNG meta-search engine to aggregate results from multiple sources
"""

import requests
import json
from typing import List, Dict, Any, Optional
from urllib.parse import urljoin


class SearXNGSearchTool:
    """
    SearXNG search tool for unlimited free web searches
    Supports both quick searches and deep comprehensive searches
    """

    def __init__(self, base_url: str = "https://search.ononoki.org"):
        """
        Initialize SearXNG search tool

        Args:
            base_url: Base URL of SearXNG instance
        """
        self.base_url = base_url.rstrip('/')
        self.search_endpoint = f"{self.base_url}/search"

        # Default search parameters
        self.default_params = {
            "format": "json",
            "safesearch": 0,
            "language": "en",
        }

        # Test connection
        self._test_connection()

    def _test_connection(self) -> bool:
        """Test connection to SearXNG instance"""
        try:
            response = requests.get(
                self.search_endpoint,
                params={**self.default_params, "q": "test"},
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            print(f"Warning: Could not connect to SearXNG at {self.base_url}")
            print(f"Error: {str(e)}")
            print("You may need to use a different instance or self-host SearXNG")
            return False

    def search(
        self,
        query: str,
        num_results: int = 10,
        categories: Optional[str] = "general",
        time_range: Optional[str] = None
    ) -> str:
        """
        Perform a web search using SearXNG

        Args:
            query: Search query string
            num_results: Number of results to return (default: 10)
            categories: Search categories (default: "general")
            time_range: Time range filter (e.g., "day", "week", "month")

        Returns:
            Formatted string with search results
        """
        try:
            params = {
                **self.default_params,
                "q": query,
                "categories": categories,
            }

            if time_range:
                params["time_range"] = time_range

            response = requests.get(
                self.search_endpoint,
                params=params,
                timeout=30,
                headers={
                    "User-Agent": "Mozilla/5.0 (Research Agent)"
                }
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("results", [])[:num_results]

            if not results:
                return f"No results found for query: {query}"

            # Format results
            formatted_results = [
                f"Query: {query}",
                f"Found {len(results)} results:\n"
            ]

            for i, result in enumerate(results, 1):
                title = result.get("title", "No title")
                url = result.get("url", "")
                content = result.get("content", "")

                formatted_results.append(f"{i}. {title}")
                formatted_results.append(f"   URL: {url}")
                if content:
                    # Limit content length
                    content_preview = content[:200] + "..." if len(content) > 200 else content
                    formatted_results.append(f"   Summary: {content_preview}")
                formatted_results.append("")

            return "\n".join(formatted_results)

        except requests.exceptions.RequestException as e:
            return f"Error performing search: {str(e)}"
        except Exception as e:
            return f"Unexpected error during search: {str(e)}"

    def deep_search(
        self,
        query: str,
        max_results: int = 20
    ) -> str:
        """
        Perform a comprehensive deep search across multiple categories

        Args:
            query: Research query
            max_results: Maximum number of results per category

        Returns:
            Comprehensive formatted search results
        """
        categories_to_search = [
            ("general", "General Web Results"),
            ("news", "News Articles"),
            ("science", "Scientific Sources"),
        ]

        all_results = [f"Deep Search Results for: '{query}'\n{'='*80}\n"]

        for category, label in categories_to_search:
            try:
                results = self._search_category(query, category, max_results)

                if results:
                    all_results.append(f"\n## {label}")
                    all_results.append("-" * 80)

                    for i, result in enumerate(results[:max_results], 1):
                        title = result.get("title", "No title")
                        url = result.get("url", "")
                        content = result.get("content", "")

                        all_results.append(f"\n{i}. {title}")
                        all_results.append(f"   URL: {url}")
                        if content:
                            content_preview = content[:300] + "..." if len(content) > 300 else content
                            all_results.append(f"   {content_preview}")

            except Exception as e:
                all_results.append(f"\nError searching {label}: {str(e)}")

        return "\n".join(all_results)

    def _search_category(
        self,
        query: str,
        category: str,
        num_results: int = 10
    ) -> List[Dict[str, Any]]:
        """
        Search a specific category

        Args:
            query: Search query
            category: Category to search
            num_results: Number of results

        Returns:
            List of search results
        """
        try:
            params = {
                **self.default_params,
                "q": query,
                "categories": category,
            }

            response = requests.get(
                self.search_endpoint,
                params=params,
                timeout=30,
                headers={
                    "User-Agent": "Mozilla/5.0 (Research Agent)"
                }
            )
            response.raise_for_status()

            data = response.json()
            return data.get("results", [])[:num_results]

        except Exception:
            return []

    def get_available_engines(self) -> List[str]:
        """
        Get list of available search engines in the SearXNG instance

        Returns:
            List of engine names
        """
        try:
            # Try to get engines from the config endpoint
            config_url = f"{self.base_url}/config"
            response = requests.get(config_url, timeout=10)

            if response.status_code == 200:
                data = response.json()
                engines = data.get("engines", [])
                return [engine.get("name") for engine in engines if "name" in engine]

        except Exception:
            pass

        return ["SearXNG aggregates 244+ search engines including Google, Bing, DuckDuckGo, and more"]


# Test the search tool
if __name__ == "__main__":
    import os
    from dotenv import load_dotenv

    load_dotenv()

    searxng_url = os.getenv("SEARXNG_URL", "https://search.ononoki.org")
    search_tool = SearXNGSearchTool(searxng_url)

    print("Testing SearXNG Search Tool\n")
    print("="*80)

    # Test basic search
    print("\nTest 1: Basic Search")
    print("-"*80)
    results = search_tool.search("LangChain tutorial", num_results=3)
    print(results)

    # Test deep search
    print("\n\nTest 2: Deep Search")
    print("-"*80)
    results = search_tool.deep_search("artificial intelligence", max_results=2)
    print(results)
