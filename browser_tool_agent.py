# 1. Standard imports
from typing import List, Dict, Any, Optional
import json, time, os
from enum import Enum
from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
# import nest_asyncio

# 2. Import BOTH tools
from strands_tools.code_interpreter import AgentCoreCodeInterpreter
from strands_tools.browser import AgentCoreBrowser

# 3. Apply asyncio patch (Crucial for browser tools in some runtimes)
# nest_asyncio.apply()

app = BedrockAgentCoreApp()

# 4. Initialize the tools
# We need to specify the region for the browser tool. 
# "us-east-1" is the standard default, but matches your deployment.
code_tool = AgentCoreCodeInterpreter()
browser_tool = AgentCoreBrowser(region="us-east-1")

# 5. Configure the Agent with BOTH tools
agent = Agent(
    # model="anthropic.claude-3-5-sonnet-20240620-v1:0", # Good balance of cost/performance
    model="anthropic.claude-3-haiku-20240307-v1:0",      # Cheapest and fastest option
    
    # 6. Update the prompt to mention the new capability
    system_prompt="""You are a helpful research assistant. 
    - Use the 'Browser' tool to find real-time information or documentation.
    - Use the 'Code Interpreter' tool for math or data analysis.
    """,
    
    # 7. Register the list of tools
    # Note: We access the .browser property, just like .code_interpreter
    tools=[
        code_tool.code_interpreter, 
        browser_tool.browser
    ]
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello!")
    result = agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()