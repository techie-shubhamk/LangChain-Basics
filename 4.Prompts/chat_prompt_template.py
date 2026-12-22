from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

# chat_template = ChatPromptTemplate([
#     SystemMessage(content="You are a helpful {domain} expert assistant."),
#     HumanMessage(content="Explain it in simple terms: {user_input}"),])

chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} expert assistant."),
    ("human", "Explain it in simple terms: {user_input}"),])

prompt = chat_template.invoke({
    'domain': 'AI',
    'user_input': 'What is LangChain?'})

print(f"Prompt: {prompt}")