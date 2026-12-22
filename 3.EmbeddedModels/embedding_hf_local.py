from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text = ["Hello world", "How are you?", "What is your name?"]
results = embedding.embed_documents(text)
print(results)