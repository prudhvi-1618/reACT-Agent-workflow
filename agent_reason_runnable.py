from dotenv import load_dotenv
from langchain.agents import create_react_agent
from langchain_community.tools import TavilySearchResults
from langchain.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain import hub
import datetime

load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")

@tool
def get_system_time(format:str = "%Y-%m-%d %H:%M:%S"):
    ''' Returns the current date and time format in specified format '''

    current_time = datetime.datetime.now()
    formatted_time = current_time.strftime(format)

    return formatted_time


search_tool = TavilySearchResults(search_depth="basic")

tools = [search_tool,get_system_time]

react_prompt = hub.pull('hwchase17/react')

react_agent_runnable = create_react_agent(tools=tools,llm=llm,prompt=react_prompt)


