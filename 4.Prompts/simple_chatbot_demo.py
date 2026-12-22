from langchain_openai import ChatOpenAI
from dotenv import load_dotenv 

load_dotenv()

model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2)
chat_history = []
while True:
    user_input = input("You: ")
    chat_history.append(f"You: {user_input}")
    if user_input.lower() in ["exit", "quit"]:
        print("Exiting the chatbot. Goodbye!")
        print("\nChat History:")
        for message in chat_history:
            print(message)
        break
    result = model.invoke(chat_history)
    print(f"Chatbot: {result.content}")
    chat_history.append(f"Chatbot: {result.content}")



    