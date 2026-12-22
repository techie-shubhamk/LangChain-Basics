from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from torch import embedding
load_dotenv()

# embeddings are used to convert text into numerical representations that can be processed by 
# machine learning models. In this example, we are using the OpenAIEmbeddings class to create embeddings for a given query.
# dimensions=32 is used for demonstration purposes. You can use the default dimensions for the model
#  or specify a different value based on your requirements.

doc = ["Hello world", "How are you?", "What is your name?"]

embeddings = OpenAIEmbeddings(model="text-embedding-3-large",dimensions=32)

results = embeddings.embed_documents(doc)
print(results)