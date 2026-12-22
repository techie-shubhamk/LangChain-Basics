from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


prompt_template1 = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", " give me a short story about {topic}")
])

prompt_template2 = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", " summarize {text} in 2 bullet points")
])

openai_model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2, max_tokens=200)

parser = StrOutputParser()

chain = prompt_template1 | openai_model | parser | prompt_template2 | openai_model | parser 

chain_result = chain.invoke({"topic": "AI"})

print(f"Final Result:\n {chain_result}")
