"""
Interactive LangGraph MCP Agent Example

This script provides an interactive chat interface with the MCP-enabled agent.
"""

import asyncio
import os
from langgraph_agent import LangGraphMCPAgent


async def interactive_chat():
    """Run an interactive chat session with the agent."""
    print("🤖 LangGraph MCP Agent - Interactive Chat")
    print("=" * 50)
    print("Type 'quit', 'exit', or 'bye' to end the conversation")
    print("Available MCP tools: desktop listing, math operations, greetings, and documentation")
    print("Powered by Groq's Llama3 model")
    print("=" * 50)
    
    agent = LangGraphMCPAgent()
    
    try:
        print("Initializing agent...")
        await agent.initialize()
        print("✅ Agent ready! Start chatting...\n")
        
        while True:
            # Get user input
            user_input = input("👤 You: ").strip()
            
            # Check for exit commands
            if user_input.lower() in ['quit', 'exit', 'bye', 'q']:
                print("👋 Goodbye!")
                break
            
            if not user_input:
                continue
            
            try:
                # Get agent response
                print("🤖 Agent: ", end="", flush=True)
                response = await agent.run(user_input)
                print(response)
                print()
                
            except Exception as e:
                print(f"❌ Error: {e}")
                print()
    
    except KeyboardInterrupt:
        print("\n👋 Chat interrupted. Goodbye!")
    
    except Exception as e:
        print(f"❌ Failed to initialize agent: {e}")
        print("Make sure your GROQ API key is set and the MCP server is available.")
    
    finally:
        await agent.close()


async def demo_examples():
    """Run some demo examples with the agent."""
    print("🤖 LangGraph MCP Agent - Demo Examples")
    print("=" * 50)
    
    agent = LangGraphMCPAgent()
    
    try:
        print("Initializing agent...")
        await agent.initialize()
        print("✅ Agent ready!\n")
        
        # Demo examples
        examples = [
            {
                "query": "What files are on my desktop?",
                "description": "Testing desktop file listing tool"
            },
            {
                "query": "Add 25 and 17",
                "description": "Testing math addition tool"
            },
            {
                "query": "Give me a greeting for Bob",
                "description": "Testing personalized greeting tool"
            },
            {
                "query": "What can you tell me about FastMCP documentation?",
                "description": "Testing documentation retrieval tool"
            }
        ]
        
        for i, example in enumerate(examples, 1):
            print(f"Example {i}: {example['description']}")
            print(f"👤 Query: {example['query']}")
            
            try:
                response = await agent.run(example['query'])
                print(f"🤖 Response: {response}")
            except Exception as e:
                print(f"❌ Error: {e}")
            
            print("-" * 50)
    
    except Exception as e:
        print(f"❌ Failed to initialize agent: {e}")
    
    finally:
        await agent.close()


def main():
    """Main function to choose between interactive chat and demo."""
    if not os.getenv("GROQ_API_KEY"):
        print("⚠️  Please set your GROQ_API_KEY environment variable")
        print("PowerShell: $env:GROQ_API_KEY='your-api-key-here'")
        print("Command Prompt: set GROQ_API_KEY=your-api-key-here")
        return
    
    print("Choose an option:")
    print("1. Interactive Chat")
    print("2. Run Demo Examples")
    print("3. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            asyncio.run(interactive_chat())
            break
        elif choice == "2":
            asyncio.run(demo_examples())
            break
        elif choice == "3":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()