from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool
import os

app = BedrockAgentCoreApp()

# ==========================================
# 1. DEFINE THE RAG TOOL
# ==========================================
@tool
def search_knowledge_base(query: str) -> str:
    """
    Search the internal HR policy document for answers.
    Use this tool whenever the user asks about rules, benefits, or office codes.
    
    Args:
        query: The keyword or topic to search for (e.g., "coffee", "vacation")
    """
    print(f"[RAG] Searching policy for: {query}")
    
    try:
        # In production, this would be: bedrock_agent.retrieve(query)
        # For this lab, we scan our local text file.
        results = []
        with open("hr_policy.txt", "r") as f:
            lines = f.readlines()
            for line in lines:
                if query.lower() in line.lower():
                    results.append(line.strip())
        
        if not results:
            return "No relevant policy found for that topic."
        
        return "Found these policy rules:\n" + "\n".join(results)
        
    except FileNotFoundError:
        return "Error: Policy document not found."

# ==========================================
# 2. CONFIGURE THE AGENT
# ==========================================
agent = Agent(
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    
    # We instruct the agent to rely ONLY on the tool for policy questions
    system_prompt="""You are the HR Policy Expert.
    - You answer questions strictly based on the company policy.
    - ALWAYS use the 'search_knowledge_base' tool to check rules.
    - Do not guess or use outside knowledge for company rules.""",
    
    tools=[search_knowledge_base]
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello!")
    result = agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()