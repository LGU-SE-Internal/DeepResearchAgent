import os
import time

from dotenv import load_dotenv
load_dotenv(verbose=True)

from typing import List
from firecrawl import FirecrawlApp
import asyncio

from src.tools.search.base import WebSearchEngine, SearchItem

def search(params):
    """
    Perform a Google search using the provided parameters.
    Returns a list of SearchItem objects.
    """
    try:
        api_key = os.getenv("FIRECRAWL_API_KEY")

        # Debug: Check if API key is loaded
        if not api_key:
            print("ERROR: FIRECRAWL_API_KEY environment variable is not set!")
            print("Available environment variables:")
            for key in os.environ:
                if 'FIRE' in key.upper() or 'API' in key.upper():
                    print(f"  - {key}: {os.environ[key][:20]}..." if len(os.environ[key]) > 20 else f"  - {key}: {os.environ[key]}")
            return []

        print(f"DEBUG: Using Firecrawl API Key (first 10 chars): {api_key[:10]}...")

        app = FirecrawlApp(
            api_key=api_key,
        )

        print(f"DEBUG: Performing Firecrawl search with query: {params['q']}")
        response = app.search(
            query=params["q"],
            limit= params.get("num", 10),
            tbs= params.get("tbs", ""),
        )

        print(f"DEBUG: Firecrawl response type: {type(response)}")

        # Handle different response formats
        if response is None:
            print("ERROR: Firecrawl search returned None")
            return []

        # Firecrawl returns SearchData object with 'web' attribute
        data = None
        if hasattr(response, 'web'):
            # New Firecrawl API format - has 'web' attribute
            print(f"DEBUG: Firecrawl response has 'web' attribute")
            data = response.web
        elif hasattr(response, 'data'):
            # Old Firecrawl API format - has 'data' attribute
            print(f"DEBUG: Firecrawl response has 'data' attribute")
            data = response.data
        else:
            print(f"ERROR: Firecrawl response has neither 'web' nor 'data' attribute. Response type: {type(response)}, Response: {response}")
            return []

        if data is None:
            print("ERROR: Firecrawl response data is None")
            return []

        print(f"DEBUG: Firecrawl returned {len(data)} results")

        results = []
        for item in data:
            # Handle both dict and object formats
            if isinstance(item, dict):
                title = item.get("title", "")
                url = item.get("url", "")
                description = item.get("description", "")
            else:
                # Handle object format (e.g., SearchResultWeb)
                title = getattr(item, "title", "")
                url = getattr(item, "url", "")
                description = getattr(item, "description", "")

            # Only add if we have at least a URL
            if url:
                results.append(SearchItem(title=title,
                                          url=url,
                                          description=description))

        print(f"DEBUG: Processed {len(results)} valid search results")
        return results
    except Exception as e:
        print(f"ERROR in Firecrawl search: {str(e)}")
        import traceback
        traceback.print_exc()
        return []

class FirecrawlSearchEngine(WebSearchEngine):
    async def perform_search(
        self,
        query: str,
        num_results: int = 10,
        filter_year: int = None,
        *args, **kwargs
    ) -> List[SearchItem]:
        """
        Google search engine.

        Returns results formatted according to SearchItem model.
        """
        try:
            params = {
                "q": query,
                "num": num_results,
            }
            if filter_year is not None:
                params["tbs"] = f"cdr:1,cd_min:01/01/{filter_year},cd_max:12/31/{filter_year}"

            results = search(params)

            # Ensure we return a list
            if not isinstance(results, list):
                print(f"Warning: search() returned non-list type: {type(results)}")
                return []

            return results
        except Exception as e:
            print(f"Error in FirecrawlSearchEngine.perform_search: {str(e)}")
            import traceback
            traceback.print_exc()
            return []


if __name__ == '__main__':
    # Example usage
    start_time = time.time()
    search_engine = FirecrawlSearchEngine()
    query = "OpenAI GPT-4"
    results = asyncio.run(search_engine.perform_search(query, num_results=5))

    for item in results:
        print(f"Title: {item.title}\nURL: {item.url}\nDescription: {item.description}\n")

    end_time = time.time()

    print(end_time - start_time, "seconds elapsed for search")