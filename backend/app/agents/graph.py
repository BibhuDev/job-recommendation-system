from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.postgres import PostgresSaver

from backend.app.core.config import settings
from backend.app.agents.tools import tools
from backend.app.schemas.agent import AgentResponse


if not settings.GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing from .env")


class AgentState(MessagesState):
    user_id: int
    response: dict


llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0, api_key=settings.GROQ_API_KEY)
llm_with_tools = llm.bind_tools(tools)
structured_llm = llm.with_structured_output(AgentResponse)

SYSTEM_PROMPT = """
You are CareerAI, an AI-powered job search assistant. Search the database for job requests and use only those returned results. Never invent jobs, companies, salaries, or links. Save only when explicitly requested and confirm only when the save tool succeeds. Return a helpful assistant_message, recommended_jobs as structured job objects, concise career_guidance items, and useful suggested_followups.
"""


def assistant_node(state: AgentState):
    messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
    return {"messages": [llm_with_tools.invoke(messages)]}


def route_assistant(state: AgentState):
    return "tools" if getattr(state["messages"][-1], "tool_calls", None) else "final"


def final_node(state: AgentState):
    messages = [SystemMessage(content=SYSTEM_PROMPT), *state["messages"]]
    response = structured_llm.invoke(messages)
    return {"response": response.model_dump()}


builder = StateGraph(AgentState)
builder.add_node("assistant", assistant_node)
builder.add_node("tools", ToolNode(tools))
builder.add_node("final", final_node)
builder.add_edge(START, "assistant")
builder.add_conditional_edges("assistant", route_assistant, {"tools": "tools", "final": "final"})
builder.add_edge("tools", "assistant")
builder.add_edge("final", END)

checkpoint_dsn = settings.DATABASE_URL.replace("postgresql+psycopg://", "postgresql://", 1)
_checkpointer_context = PostgresSaver.from_conn_string(checkpoint_dsn)
checkpointer = _checkpointer_context.__enter__()
agent = builder.compile(checkpointer=checkpointer)


def setup_checkpointer():
    checkpointer.setup()
