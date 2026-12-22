from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

load_dotenv()

model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2)

# chat_history = [
#     SystemMessage(content="You are a helpful assistant."),
#     HumanMessage(content="Hello! Can you help me with a question?"),
# ]

# result = model.invoke(chat_history)
# chat_history.append(AIMessage(content=result.content))

# print(f"Chatbot: {chat_history}")

chat_history = [
    SystemMessage(content="You are a helpful assistant."),]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chatbot. Goodbye!")
        print("\nChat History:")
        print(f"{chat_history}")
       
    
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    
    print(f"Chatbot: {result.content}")