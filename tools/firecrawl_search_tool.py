from crewai.tools import tool
from firecrawl import FirecrawlApp
import os
from dotenv import load_dotenv

load_dotenv()

@tool("Quick Web Search with Firecrawl")
def firecrawl_search_tool(query: str) -> str:
    """
    Performs a quick real-time search using Firecrawl and returns summarized results.
    
    Args:
        query (str): The search query to look for on the web
        
    Returns:
        str: Formatted search results with titles, URLs, and descriptions
    """
    try:
        
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            return "Error: Firecrawl API key not found. Please set FIRECRAWL_API_KEY in your .env file."
        
        app = FirecrawlApp(api_key=api_key)
        
        
        result = app.search(query)
        
        if not result.success:
            return f"Search failed: {result.error if hasattr(result, 'error') else 'Unknown error'}"
        
    
        if not result.data or len(result.data) == 0:
            return f"No search results found for query: {query}"
        
        
        formatted_results = []
        for i, item in enumerate(result.data[:5], 1):
            title = item.get('title', 'No title')
            url = item.get('url', 'No URL')
            description = item.get('description', 'No description available')
            
            formatted_results.append(f"{i}. **{title}**\n   URL: {url}\n   Description: {description}\n")
        
        search_summary = f"**Top Search Results for: '{query}'**\n\n" + "\n".join(formatted_results)
        
        return search_summary
        
    except Exception as e:
        return f"Error performing search: {str(e)}"