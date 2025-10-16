"""
LangGraph Agent with MCP Tools Integration

This agent demonstrates how to use MCP tools within a LangGraph workflow.
"""

import asyncio
import json
from typing import Annotated, Dict, List, Any, TypedDict, Optional
from pydantic import BaseModel, Field

from fastmcp import Client
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_core.tools import BaseTool
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from mcp import types as mcp_types
import os


class AgentState(TypedDict):
    """The state of the agent conversation."""
    messages: Annotated[List[BaseMessage], add_messages]


class DesktopTool(BaseTool):
    """Tool to list desktop files."""
    name: str = "desktop"
    description: str = "List the files in the user's desktop directory"
    client: Client
    
    def __init__(self, client: Client):
        super().__init__()
        self.client = client
    
    def _run(self) -> str:
        """List desktop files."""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(self._arun())
        finally:
            loop.close()
    
    async def _arun(self) -> str:
        """List desktop files asynchronously."""
        try:
            result = await self.client.call_tool("desktop", arguments={})
            if result and len(result) > 0:
                if isinstance(result[0], mcp_types.TextContent):
                    files = eval(result[0].text)  # Convert string list back to list
                    return "\n".join([f"- {f}" for f in files])
                else:
                    return str(result[0])
            return "No files found"
        except Exception as e:
            return f"Error listing desktop files: {str(e)}"


class AddTool(BaseTool):
    """Tool to add two numbers."""
    name: str = "add"
    description: str = "Add two numbers together"
    client: Client
    
    def __init__(self, client: Client):
        super().__init__()
        self.client = client
    
    def _run(self, a: int, b: int) -> str:
        """Add two numbers."""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(self._arun(a=a, b=b))
        finally:
            loop.close()
    
    async def _arun(self, a: int, b: int) -> str:
        """Add two numbers asynchronously."""
        try:
            result = await self.client.call_tool("add", arguments={"a": a, "b": b})
            if result and len(result) > 0:
                if isinstance(result[0], mcp_types.TextContent):
                    return f"The sum of {a} and {b} is {result[0].text}"
                else:
                    return f"The sum of {a} and {b} is {result[0]}"
            return "No result"
        except Exception as e:
            return f"Error adding numbers: {str(e)}"


class GreetingTool(BaseTool):
    """Tool to get personalized greetings."""
    name: str = "get_greeting"
    description: str = "Get a personalized greeting for a person"
    client: Client
    
    def __init__(self, client: Client):
        super().__init__()
        self.client = client
    
    def _run(self, name: str) -> str:
        """Get greeting for a person."""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(self._arun(name=name))
        finally:
            loop.close()
    
    async def _arun(self, name: str) -> str:
        """Get greeting asynchronously."""
        try:
            result = await self.client.call_tool("get_greeting", arguments={"name": name})
            if result and len(result) > 0:
                if isinstance(result[0], mcp_types.TextContent):
                    return result[0].text
                else:
                    return str(result[0])
            return "No greeting generated"
        except Exception as e:
            return f"Error getting greeting: {str(e)}"


class DocsTool(BaseTool):
    """Tool to get FastMCP documentation."""
    name: str = "get_fastmcp_docs"
    description: str = "Get the FastMCP documentation content"
    client: Client
    
    def __init__(self, client: Client):
        super().__init__()
        self.client = client
    
    def _run(self) -> str:
        """Get documentation."""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            return loop.run_until_complete(self._arun())
        finally:
            loop.close()
    
    async def _arun(self) -> str:
        """Get documentation asynchronously."""
        try:
            result = await self.client.call_tool("get_fastmcp_docs", arguments={})
            if result and len(result) > 0:
                if isinstance(result[0], mcp_types.TextContent):
                    # Truncate if too long
                    content = result[0].text
                    if len(content) > 1000:
                        content = content[:1000] + "...\n[Content truncated for brevity]"
                    return content
                else:
                    return str(result[0])
            return "No documentation found"
        except Exception as e:
            return f"Error getting documentation: {str(e)}"


class LangGraphMCPAgent:
    """A LangGraph agent that uses MCP tools."""
    
    def __init__(self, mcp_server_path: str = "mcp_server.py"):
        self.mcp_server_path = mcp_server_path
        self.client = None
        self.tools = []
        self.llm = None
        self.graph = None
    
    async def initialize(self):
        """Initialize the agent with MCP tools and LangGraph."""
        # Initialize Groq LLM
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable is required")
        
        self.llm = ChatGroq(
            model="llama-3.1-8b-instant",
            temperature=0,
            api_key=api_key
        )
        
        # Connect to MCP server
        self.client = Client(self.mcp_server_path)
        await self.client.__aenter__()
        
        # Get available tools from MCP server
        mcp_tools = await self.client.list_tools()
        print(f"Available MCP tools: {[tool.name for tool in mcp_tools]}")
        
        # Convert MCP tools to LangChain tools
        self.tools = []
        
        # Create specific tools based on available MCP tools
        available_tool_names = [tool.name for tool in mcp_tools]
        
        if "desktop" in available_tool_names:
            self.tools.append(DesktopTool(client=self.client))
        
        if "add" in available_tool_names:
            self.tools.append(AddTool(client=self.client))
        
        if "get_greeting" in available_tool_names:
            self.tools.append(GreetingTool(client=self.client))
        
        if "get_fastmcp_docs" in available_tool_names:
            self.tools.append(DocsTool(client=self.client))
        
        # Bind tools to LLM
        self.llm_with_tools = self.llm.bind_tools(self.tools)
        
        # Create LangGraph workflow
        self._create_graph()
    
    def _create_graph(self):
        """Create the LangGraph workflow."""
        # Create the graph
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("agent", self._agent_node)
        workflow.add_node("tools", ToolNode(self.tools))
        
        # Add edges
        workflow.add_edge(START, "agent")
        workflow.add_conditional_edges(
            "agent",
            self._should_continue,
            {"continue": "tools", "end": END}
        )
        workflow.add_edge("tools", "agent")
        
        # Compile the graph
        self.graph = workflow.compile()
    
    async def _agent_node(self, state: AgentState) -> Dict[str, List[BaseMessage]]:
        """The main agent node that processes messages."""
        messages = state["messages"]
        response = await self.llm_with_tools.ainvoke(messages)
        return {"messages": [response]}
    
    def _should_continue(self, state: AgentState) -> str:
        """Determine if the agent should continue or end."""
        messages = state["messages"]
        last_message = messages[-1]
        
        # If there are tool calls, continue to tools
        if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
            return "continue"
        else:
            return "end"
    
    async def run(self, user_input: str) -> str:
        """Run the agent with user input."""
        if not self.graph:
            raise ValueError("Agent not initialized. Call initialize() first.")
        
        # Create initial state
        initial_state = AgentState(messages=[HumanMessage(content=user_input)])
        
        # Run the graph
        result = await self.graph.ainvoke(initial_state)
        
        # Get the final response
        final_message = result["messages"][-1]
        if hasattr(final_message, 'content'):
            return final_message.content
        else:
            return str(final_message)
    
    async def close(self):
        """Clean up resources."""
        if self.client:
            await self.client.__aexit__(None, None, None)


async def main():
    """Example usage of the LangGraph MCP Agent."""
    # Make sure to set your Groq API key
    # os.environ["GROQ_API_KEY"] = "your-api-key-here"
    
    agent = LangGraphMCPAgent()
    
    try:
        print("Initializing agent...")
        await agent.initialize()
        print("Agent initialized successfully!")
        
        # Example interactions
        examples = [
            "What files are on the desktop?",
            "Add the numbers 15 and 27",
            "Give me a greeting for Alice",
            "Can you get the FastMCP documentation?"
        ]
        
        for example in examples:
            print(f"\n🤖 User: {example}")
            response = await agent.run(example)
            print(f"🤖 Agent: {response}")
            print("-" * 50)
    
    except Exception as e:
        print(f"Error: {e}")
    
    finally:
        await agent.close()


if __name__ == "__main__":
    # Check if Groq API key is set
    if not os.getenv("GROQ_API_KEY"):
        print("⚠️  Please set your GROQ_API_KEY environment variable")
        print("Example: $env:GROQ_API_KEY='your-api-key-here'")
        exit(1)
    
    asyncio.run(main())