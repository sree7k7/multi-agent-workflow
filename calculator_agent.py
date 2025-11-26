# 1. Standard imports
from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent

# 2. Import the new tool wrapper
from strands_tools.code_interpreter import AgentCoreCodeInterpreter

# 3. Initialize the application
app = BedrockAgentCoreApp()

# 4. Initialize the Code Interpreter tool
# This connects your agent to the secure, sandboxed execution environment.
code_interpreter = AgentCoreCodeInterpreter()

# 5. Configure the Agent
agent = Agent(
    model="anthropic.claude-3-haiku-20240307-v1:0",
    
    # 6. Update the instructions
    system_prompt="You are a helpful assistant. Use the Code Interpreter tool for math, data analysis, or complex logic.",
    
    # 7. Give the tool to the agent
    tools=[code_interpreter.code_interpreter] 
)

# 8. Define the entry point 
@app.entrypoint
def invoke(payload):
    # 9. Get user input
    user_message = payload.get("prompt", "Hello!")
    
    # 10. Run the agent
    result = agent(user_message)
    
    # 11. Return the answer
    return {"result": result.message}

# 12. Build helper
if __name__ == "__main__":
    app.run()