from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


history = []
user_input = "What is LangChain?"
chat_template = ChatPromptTemplate([
    ("system", "You are a helpful {domain} expert assistant."),
    MessagesPlaceholder(variable_name="history"),
    ("human", "Explain it in simple terms: {user_input}"),])

# history.extend()


print(chat_template.messages)

prompt = chat_template.invoke({'domain': 'AI', 'user_input': user_input, 'history': history})

print(prompt)
model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.7 , max_tokens=100)

chain = chat_template | model
result = chain.invoke({
    'domain': 'AI',
    'user_input': user_input,
    'history': history
})

# Append both sides of the exchange to the history
history.append(HumanMessage(content=user_input))
history.append(AIMessage(content=result.content))

print(f"AI Response: {result.content}")
print(f"Conversation History:{history}")
