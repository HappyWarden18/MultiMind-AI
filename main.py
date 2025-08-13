import os
import sys
from dotenv import load_dotenv


sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from crew import ChatgptCloneCrew, run_crew_with_query


load_dotenv()

def run():
    """Run the ChatGPT clone crew with different example queries."""
    
    
    test_queries = [
        "What is the current weather in New York?",  # Should trigger search agent
        "Give me a comprehensive analysis of renewable energy trends in 2024",  # Should trigger research agent
        "Extract the top 3 trending repositories from https://github.com/trending",  # Should trigger scraper agent
        "Create a detailed concept for a serene mountain landscape painting",  # Should trigger image agent
        "What is 2 + 2?",  # Should be answered directly by chat agent
    ]
    
    print("🤖 CrewAI ChatGPT Clone with Gemini")
    print("=" * 50)
    
    while True:
        print("\nChoose an option:")
        print("1. Use predefined test queries")
        print("2. Enter your own query")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            print("\nPredefined test queries:")
            for i, query in enumerate(test_queries, 1):
                print(f"{i}. {query}")
            
            try:
                query_choice = int(input("\nSelect a query (1-5): ")) - 1
                if 0 <= query_choice < len(test_queries):
                    user_query = test_queries[query_choice]
                else:
                    print("Invalid selection!")
                    continue
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue
                
        elif choice == "2":
            user_query = input("\nEnter your query: ").strip()
            if not user_query:
                print("Query cannot be empty!")
                continue
                
        elif choice == "3":
            print("Goodbye!")
            break
            
        else:
            print("Invalid choice! Please select 1, 2, or 3.")
            continue
        
        
        print(f"\n🔄 Processing query: {user_query}")
        print("-" * 60)
        
        try:
            result = run_crew_with_query(user_query)
            print("\n✅ Response:")
            print("=" * 60)
            print(result)
            print("=" * 60)
            
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")
        
        print("\n" + "="*60)

if __name__ == "__main__":
    run()




