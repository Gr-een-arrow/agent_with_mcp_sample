# LangGraph MCP Agent

A Simple Agent built with LangGraph that integrates with Model Context Protocol (MCP) tools. This agent demonstrates how to use MCP tools within a LangGraph workflow for building intelligent applications.

## Features

- **LangGraph Integration**: Uses LangGraph for building conversational AI workflows
- **MCP Tool Support**: Seamlessly integrates with MCP server tools
- **Async Operations**: Fully asynchronous implementation for better performance
- **Interactive Chat**: Provides both programmatic and interactive interfaces
- **Tool Binding**: Automatically converts MCP tools to LangChain-compatible tools

## Available MCP Tools

The agent comes with the following MCP tools from `mcp_server.py`:

1. **desktop()** - Lists files in the user's desktop directory
2. **add(a, b)** - Performs mathematical addition of two numbers
3. **get_greeting(name)** - Returns a personalized greeting
4. **get_fastmcp_docs()** - Retrieves FastMCP documentation

## Setup

### Prerequisites

- Python 3.8+
- Groq API key

### Installation

1. **Install dependencies**:
   ```powershell
   python setup.py
   ```
   
   Or manually:
   ```powershell
   pip install -r requirements.txt
   ```

2. **Set Groq API key**:
   ```powershell
   # PowerShell
   $env:GROQ_API_KEY='your-api-key-here'
   
   # Command Prompt
   set GROQ_API_KEY=your-api-key-here
   ```

## Usage

### 1. Interactive Chat

Run the interactive chat interface:

```powershell
python interactive_agent.py
```

Choose option 1 for interactive chat. Example conversation:

```
👤 You: What files are on my desktop?
🤖 Agent: I found several files on your desktop: Documents folder, image.png, notes.txt...

👤 You: Add 15 and 27
🤖 Agent: The sum of 15 and 27 is 42.

👤 You: Give me a greeting for Alice
🤖 Agent: Hello, Alice!
```

### 2. Demo Examples

Run pre-defined examples:

```powershell
python interactive_agent.py
```

Choose option 2 to see demo examples.

### 3. Programmatic Usage

```python
import asyncio
from langgraph_agent import LangGraphMCPAgent

async def example():
    agent = LangGraphMCPAgent()
    await agent.initialize()
    
    response = await agent.run("What files are on my desktop?")
    print(response)
    
    await agent.close()

asyncio.run(example())
```

## Architecture

### Components

1. **LangGraphMCPAgent**: Main agent class that orchestrates the workflow
2. **MCPTool**: Wrapper class that converts MCP tools to LangChain tools
3. **AgentState**: TypedDict that defines the conversation state
4. **Graph Workflow**: LangGraph state machine with agent and tool nodes

### Workflow

```
START → Agent Node → Should Continue? → Tool Node → Agent Node → END
                         ↓
                        END
```

1. **Agent Node**: Processes user input and decides whether to use tools
2. **Tool Node**: Executes MCP tools when requested by the agent
3. **Conditional Logic**: Determines whether to continue with tools or end

## File Structure

```
mcp/
├── langgraph_agent.py      # Main agent implementation
├── interactive_agent.py    # Interactive chat interface
├── mcp_client.py           # Original MCP client
├── mcp_server.py           # MCP server with tools
├── setup.py                # Setup script
├── requirements.txt        # Dependencies
└── README.md              # This file
```

## Configuration

### Environment Variables

- `GROQ_API_KEY`: Required for LLM functionality (using Groq's Llama3 model)

### Customization

You can customize the agent by:

1. **Adding new MCP tools** in `mcp_server.py`
2. **Modifying the LLM model** in `LangGraphMCPAgent.__init__()`
3. **Extending the workflow** in `_create_graph()` method
4. **Customizing tool conversion** in the `MCPTool` class

## Error Handling

The agent includes comprehensive error handling for:

- Missing API keys
- MCP server connection issues
- Tool execution errors
- Groq API failures

## Troubleshooting

### Common Issues

1. **"GROQ_API_KEY environment variable is required"**
   - Solution: Set your Groq API key as shown in setup

2. **MCP server connection errors**
   - Solution: Ensure `mcp_server.py` is in the same directory

3. **Tool execution failures**
   - Solution: Check that all required dependencies are installed

### Debug Mode

Enable debug logging by setting the environment variable:

```powershell
$env:LANGGRAPH_DEBUG='true'
```

## Contributing

Feel free to contribute by:

1. Adding new MCP tools
2. Improving error handling
3. Enhancing the conversation flow
4. Adding new agent capabilities

## License

This project is provided as an example for educational purposes.