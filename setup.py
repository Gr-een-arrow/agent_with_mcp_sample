"""
Setup script for the LangGraph MCP Agent
"""

import subprocess
import sys
import os


def install_requirements():
    """Install required packages."""
    print("Installing required packages...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing requirements: {e}")
        return False
    return True


def check_api_key():
    """Check if Groq API key is set."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("⚠️  Groq API key not found!")
        print("Please set your GROQ_API_KEY environment variable:")
        print("PowerShell: $env:GROQ_API_KEY='your-api-key-here'")
        print("Command Prompt: set GROQ_API_KEY=your-api-key-here")
        return False
    else:
        print("✅ Groq API key is set!")
        return True


def main():
    """Main setup function."""
    print("🚀 Setting up LangGraph MCP Agent...")
    print("=" * 50)
    
    # Install requirements
    if not install_requirements():
        return
    
    print("\n" + "=" * 50)
    
    # Check API key
    check_api_key()
    
    print("\n" + "=" * 50)
    print("🎉 Setup complete!")
    print("\nTo run the agent:")
    print("python langgraph_agent.py")


if __name__ == "__main__":
    main()