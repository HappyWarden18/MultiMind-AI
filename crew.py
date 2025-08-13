import os
from typing import List
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
import google.generativeai as genai
from dotenv import load_dotenv

from crewai_tools import FirecrawlSearchTool, FirecrawlScrapeWebsiteTool


from tools.firecrawl_search_tool import firecrawl_search_tool
from tools.firecrawl_research_tool import firecrawl_research_tool
from tools.firecrawl_extract_tool import firecrawl_extract_tool
from tools.gemini_image_tool import gemini_image_tool


load_dotenv()


def setup_gemini_llm():
    
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY not found in environment variables")
    
    
    from crewai import LLM
    
    llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key,
        temperature=0.7
    )
    return llm

@CrewBase
class ChatgptCloneCrew:
    """ChatgptCloneCrew using CrewBase for structured agent and task definition."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        # Set up Gemini LLM
        self.llm = setup_gemini_llm()

    @agent
    def chat_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["chat_agent"],
            llm=self.llm,
            verbose=True,
            allow_delegation=True
        )

    @agent
    def search_agent(self) -> Agent:
        
        return Agent(
            config=self.agents_config["search_agent"],
            tools=[firecrawl_search_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    @agent
    def research_agent(self) -> Agent:
        """Agent specialized in deep research and analysis"""
        return Agent(
            config=self.agents_config["research_agent"],
            tools=[firecrawl_research_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    @agent
    def scraper_agent(self) -> Agent:
        """Agent specialized in web data extraction"""
        return Agent(
            config=self.agents_config["scraper_agent"],
            tools=[firecrawl_extract_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    @agent
    def image_agent(self) -> Agent:
        """Agent specialized in image concept generation"""
        return Agent(
            config=self.agents_config["image_agent"],
            tools=[gemini_image_tool],
            llm=self.llm,
            verbose=True,
            allow_delegation=False
        )

    @task
    def answer_user_query_task(self) -> Task:
        """Main task to process user queries and coordinate responses"""
        return Task(
            config=self.tasks_config["answer_user_query_task"],
            agent=self.chat_agent(),
        )

    @task
    def search_task(self) -> Task:
        """Task for real-time web search"""
        return Task(
            config=self.tasks_config["search_task"],
            agent=self.search_agent(),
        )

    @task
    def research_task(self) -> Task:
        """Task for comprehensive research"""
        return Task(
            config=self.tasks_config["research_task"],
            agent=self.research_agent(),
        )

    @task
    def extract_task(self) -> Task:
        """Task for web data extraction"""
        return Task(
            config=self.tasks_config["extract_task"],
            agent=self.scraper_agent(),
        )

    @task
    def image_generation_task(self) -> Task:
        """Task for image concept generation"""
        return Task(
            config=self.tasks_config["image_generation_task"],
            agent=self.image_agent(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates and returns the crew with all agents and tasks"""
        return Crew(
            agents=[self.chat_agent(), self.search_agent()],  
            tasks=[self.answer_user_query_task(), self.search_task()], 
            process=Process.sequential,
            verbose=True,
            
        )

def run_crew_with_query(user_input: str) -> str:
    """
    Convenience function to run the crew with a user query
    
    Args:
        user_input (str): The user's query or request
        
    Returns:
        str: The crew's response
    """
    try:
        crew_instance = ChatgptCloneCrew()
        result = crew_instance.crew().kickoff(inputs={"user_input": user_input})
        
        # Extract the result text
        if hasattr(result, "raw"):
            return result.raw
        else:
            return str(result)
            
    except Exception as e:
        return f"Error running crew: {str(e)}"