from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_classic.agents import create_tool_calling_agent, AgentExecutor
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.memory import ConversationSummaryMemory

from llm import *
from agent import *
from tools import file_write_tool, rag_search_tool
from vectorstore import *


memory = ConversationSummaryMemory(
    llm = llm,
    memory_key = "chat_history",
    return_message = True
)

search = DuckDuckGoSearchRun()
tools = [file_write_tool, rag_search_tool, search]

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a helpful AI assistant with access to documentation and file writing capabilities.
    When a user asks a question, you should:
    1. FIRST use the search_documentation tool to check if the information exists in the loaded documentation
    2. Use the information from the docs to answer questions accurately
    3. Use the write_files tool when you need to create or modify files
    
    Always prioritize information from the documentation when available."""),
    MessagesPlaceholder(variable_name="chat_history", optional=True),
    ("human", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

agent = create_tool_calling_agent(llm, tools, prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)

print("✅ RAG Agent initialized successfully!")
print("Type 'exit', 'quit', or 'bye' to end the conversation.\n")

while True:
    user_message = input("🧑 You: ")

    if user_message.lower() in ["exit", "quit", "bye"]:
        print("🤖 AI: See You Soon Buddy! 👋")
        break

    try:
        response = agent_executor.invoke({
            "input": user_message,
            "chat_history": memory.chat_history
        })
        print(f"🤖 AI: {response['output']}\n")
    except Exception as e:
        print(f"❌ Error: {e}\n")
