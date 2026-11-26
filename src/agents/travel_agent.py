
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_tavily import TavilySearch

from src.tools.tavily_tool import tavily_search_tool
from src.config.config import GROQ_API_KEY
from src.utils.logger import get_logger


logger =get_logger(__name__)


model = ChatGroq(
    model="openai/gpt-oss-120b",   # or "llama-3.3-70b-versatile"
    temperature=0.7)


# 3. Define system prompt
system_prompt = """
You are an expert AI travel planner.
Use the search tool when needed to get accurate, up-to-date information.
"""

# 2. Create Tavily tool
tavily_tool = TavilySearch(max_results=5)



# 4. Create agent (correct way)
agent = create_agent(
    model=model,
    tools=[tavily_tool],
    system_prompt=system_prompt,
)

# 5. Run it
result = agent.invoke({
    "messages": [{"role": "user", "content": "Plan a 5-day trip to Japan"}]
})

print(result["messages"][-1].content)
agent

logger.info("AGENT SUCCESSFUL")