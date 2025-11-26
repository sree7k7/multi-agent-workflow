from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool  # import tool

app = BedrockAgentCoreApp()

# 2. Define the tool
@tool
def get_weather(city: str) -> str:
    """
    Get the current weather for a given city name.

    Args:
        city: The name of the city(e.g: "Mumbai", "new york") 
    """
    # This is where you would normally call a real weather API.
    # Fo this demo. we return a similated response.
    print(f"DEBUG: Tool was called for city='[{city}]'")
    return f"The weather in {city} is sunny and 25°c degrees celsius"

    # 3. register the tool

agent = Agent(
        # model="anthropic.claude-3-5-sonnet-20240620-v1:0",
        system_prompt="You are a helpful weather assistant.",
        tools=[get_weather]
    )

@app.entrypoint
def invoke(payload):
        # standard invoke logic
    user_message = payload.get("prompt", "Hello!")
    result = agent(user_message)
    return {"response": result}

if __name__ == "__main__":
    app.run()