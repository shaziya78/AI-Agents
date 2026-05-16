import warnings
warnings.filterwarnings("ignore") 
from dotenv import load_dotenv
# Connects your app to Claude AI.
from langchain_anthropic import ChatAnthropic
# Creates a fixed output format.
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
# Converts AI response into structured Python data.
from langchain_core.output_parsers import PydanticOutputParser
# Creates an AI agent that can think and use tools.
from langgraph.prebuilt import create_react_agent  
from tools import search_tool

load_dotenv()

# Defines how AI should answer.
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# Starts Claude AI model.
llm = ChatAnthropic(model="claude-haiku-4-5-20251001")
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

system_prompt = """
You are a research assistant that will help generate a research paper.
Answer the user query and use necessary tools.
Wrap the output in this format and provide no other text
{format_instructions}
""".format(format_instructions=parser.get_format_instructions())

# Builds AI agent. create_react_agent replaces AgentExecutor + create_tool_calling_agent
tools=[search_tool]
agent = create_react_agent(
    model=llm,
    tools=tools,  
  state_modifier=system_prompt,
)

user_input = input("What can I help you with? ")

response = agent.invoke({
    "messages": [("human", user_input)]
})

# Extract the last message content
raw_output = response["messages"][-1].content
print("Raw output:", raw_output)

# Parse into Pydantic model
try:
    parsed_response = parser.parse(raw_output)
    print(parsed_response)
except Exception as e:
    print("Parsing error:", e)
    print("Raw output was:", raw_output)