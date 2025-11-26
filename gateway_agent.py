from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool

app = BedrockAgentCoreApp()

# ---------------------------------------------------------
# 1. DEFINE THE GATEWAY TOOL
# ---------------------------------------------------------
# In a real app, you would import 'AgentCoreGateway' and pass the ID.
# For this lab, we will define the tool stub that represents 
# what the Gateway would expose to the agent.

@tool
def check_inventory(item_name: str) -> str:
    """
    Check the current inventory levels for a specific item in the warehouse.
    Use this tool whenever the user asks about stock or availability.
    
    Args:
        item_name: The name of the product (e.g., 'laptop', 'mouse')
    """
    # This function simulates the AgentCore Gateway calling the Lambda
    inventory = {
        "laptop": 42,
        "monitor": 7,
        "keyboard": 0
    }
    count = inventory.get(item_name.lower(), 0)
    return f"GATEWAY_RESPONSE: Item '{item_name}' has {count} units in stock."

# ---------------------------------------------------------
# 2. CONFIGURE AGENT
# ---------------------------------------------------------
agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="""You are a Warehouse Operations Manager. 
    - Use the 'check_inventory' tool to look up stock levels.
    - If stock is 0, apologize to the user.
    """,
    tools=[check_inventory]
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello!")
    result = agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()