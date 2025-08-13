# src/crewai_chatgpt_clone/tools/firecrawl_research_tool.py

from crewai.tools import tool
from firecrawl import FirecrawlApp
import os
from dotenv import load_dotenv

load_dotenv()

@tool("Deep Research with Firecrawl")
def firecrawl_research_tool(topic: str) -> str:
    """
    Conducts comprehensive research on a topic using Firecrawl's deep research capabilities.
    
    Args:
        topic (str): The research topic or question to investigate thoroughly
        
    Returns:
        str: Detailed research report with insights from multiple sources
    """
    try:
        # Initialize Firecrawl with API key
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            return "Error: Firecrawl API key not found. Please set FIRECRAWL_API_KEY in your .env file."
        
        app = FirecrawlApp(api_key=api_key)
        
        # Perform deep research
        # Note: This uses Firecrawl's research endpoint which may have different parameters
        # Adjust based on the actual Firecrawl API documentation
        result = app.research(
            query=topic,
            # Add any additional parameters as needed
        )
        
        if not result.success:
            return f"Research failed: {result.error if hasattr(result, 'error') else 'Unknown error'}"
        
        # Format research results
        research_data = result.data
        
        if not research_data:
            return f"No research data found for topic: {topic}"
        
        # Extract key information from research results
        research_report = f"# Deep Research Report: {topic}\n\n"
        
        # Handle different possible data structures
        if isinstance(research_data, dict):
            if 'summary' in research_data:
                research_report += f"## Executive Summary\n{research_data['summary']}\n\n"
            
            if 'findings' in research_data:
                research_report += "## Key Findings\n"
                findings = research_data['findings']
                if isinstance(findings, list):
                    for i, finding in enumerate(findings, 1):
                        research_report += f"{i}. {finding}\n"
                else:
                    research_report += f"{findings}\n"
                research_report += "\n"
            
            if 'sources' in research_data:
                research_report += "## Sources\n"
                sources = research_data['sources']
                if isinstance(sources, list):
                    for i, source in enumerate(sources, 1):
                        if isinstance(source, dict):
                            title = source.get('title', 'Untitled')
                            url = source.get('url', 'No URL')
                            research_report += f"{i}. [{title}]({url})\n"
                        else:
                            research_report += f"{i}. {source}\n"
                else:
                    research_report += f"{sources}\n"
        
        elif isinstance(research_data, str):
            research_report += research_data
        
        else:
            research_report += str(research_data)
        
        return research_report
        
    except Exception as e:
        return f"Error conducting research: {str(e)}"