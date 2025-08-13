

from crewai.tools import tool
from firecrawl import FirecrawlApp
import os
from dotenv import load_dotenv

load_dotenv()

@tool("Web Data Extraction with Firecrawl")
def firecrawl_extract_tool(input_data: str) -> str:
    """
    Extracts specific data from a website using Firecrawl based on URL and instructions.
    
    Args:
        input_data (str): Input in the format "URL|extraction instructions"
                         Example: "https://github.com/trending|Extract the top 5 trending repositories"
        
    Returns:
        str: Extracted data formatted according to the instructions
    """
    try:
        # Parse input data
        parts = input_data.split("|", 1)
        if len(parts) != 2:
            return "Invalid input format. Please use: URL|extraction instructions"
        
        url, instructions = parts
        url = url.strip()
        instructions = instructions.strip()
        
        # Initialize Firecrawl with API key
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            return "Error: Firecrawl API key not found. Please set FIRECRAWL_API_KEY in your .env file."
        
        app = FirecrawlApp(api_key=api_key)
        
        # Extract data from the URL
        result = app.extract(
            url=url,
            schema={
                "type": "object",
                "properties": {
                    "extracted_data": {
                        "type": "string",
                        "description": instructions
                    }
                }
            }
        )
        
        if not result.success:
            return f"Extraction failed: {result.error if hasattr(result, 'error') else 'Unknown error'}"
        
        # Format extracted data
        extraction_report = f"# Data Extraction Report\n\n"
        extraction_report += f"**Source URL:** {url}\n"
        extraction_report += f"**Extraction Task:** {instructions}\n\n"
        extraction_report += "## Extracted Data\n\n"
        
        # Handle the extracted data
        if result.data:
            if isinstance(result.data, dict):
                if 'extracted_data' in result.data:
                    extraction_report += result.data['extracted_data']
                else:
                    # If the schema wasn't followed exactly, extract any available data
                    for key, value in result.data.items():
                        extraction_report += f"**{key}:** {value}\n"
            elif isinstance(result.data, str):
                extraction_report += result.data
            else:
                extraction_report += str(result.data)
        else:
            extraction_report += "No data was extracted from the specified URL."
        
        return extraction_report
        
    except Exception as e:
        return f"Error extracting data: {str(e)}"