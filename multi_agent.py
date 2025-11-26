from bedrock_agentcore import BedrockAgentCoreApp
from strands import Agent, tool
from strands_tools.code_interpreter import AgentCoreCodeInterpreter
from strands_tools.browser import AgentCoreBrowser
import nest_asyncio

# Apply patch for browser tool
# nest_asyncio.apply()

app = BedrockAgentCoreApp()

# ==========================================
# 1. DEFINE THE TOOLS
# ==========================================
code_tool = AgentCoreCodeInterpreter()
browser_tool = AgentCoreBrowser(region="us-east-1")

# ==========================================
# 2. DEFINE THE "WORKER" AGENTS
# ==========================================

# WORKER 1: The Math Expert
# It has a specific system prompt and ONLY the coding tool.
math_agent = Agent(
    name="MathAnalyst",
    model="anthropic.claude-3-haiku-20240307-v1:0",
    system_prompt="You are a math expert. Write and execute Python code to solve calculation problems.",
    tools=[code_tool.code_interpreter]
)

# WORKER 2: The Web Researcher
# It has a specific system prompt and ONLY the browser tool.
research_agent = Agent(
    name="WebResearcher",
    model="anthropic.claude-3-haiku-20240307-v1:0",
    system_prompt="You are a web researcher. Use the browser to find live information.",
    tools=[browser_tool.browser]
)

# ==========================================
# 3. DEFINE THE "MANAGER" (SUPERVISOR)
# ==========================================
# The Manager doesn't have tools. It has OTHER AGENTS as tools.
# This allows it to delegate tasks.

@tool
def ask_math_analyst(question: str) -> str:
    """
    Delegate a math or logic problem to the Math Analyst agent.
    Args:
        question: The math problem to solve.
    """
    return math_agent(question).message

@tool
def ask_web_researcher(question: str) -> str:
    """
    Delegate a research task to the Web Researcher agent.
    Args:
        question: The topic to research on the internet.
    """
    return research_agent(question).message

# The Main Agent you actually talk to
manager_agent = Agent(
    name="Manager",
    model="anthropic.claude-3-5-sonnet-20240620-v1:0",
    system_prompt="""You are a Research Manager. 
    - Break down complex user requests into sub-tasks.
    - Delegate math tasks to the 'ask_math_analyst' tool.
    - Delegate search tasks to the 'ask_web_researcher' tool.
    - Combine their answers into a final report.""",
    tools=[ask_math_analyst, ask_web_researcher]
)

@app.entrypoint
def invoke(payload):
    user_message = payload.get("prompt", "Hello!")
    # We only talk to the Manager
    result = manager_agent(user_message)
    return {"result": result.message}

if __name__ == "__main__":
    app.run()