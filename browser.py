from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent
from strands_tools.browser import AgentCoreBrowser
import nest_asyncio

# Apply asyncio patch (Crucial for browser tools in some runtimes)
nest_asyncio.apply()

# Initialize the application
app = BedrockAgentCoreApp()

# initialize the browser tool

browser_tool = AgentCoreBrowser(region="us-east-1")

# Configure the agent
agent = Agent(
    # model="anthropic.claude-3-haiku-20240307-v1:0",
    system_prompt="""You are a helpful assistant. Use the browser tool to find the information.
    Get the information based on the request.    
     """,
     tools=[browser_tool.browser]
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello!")
    result = agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()