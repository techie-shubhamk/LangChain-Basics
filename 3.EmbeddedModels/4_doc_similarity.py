from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large", dimensions=300)

cricketers = [
    "Virat Kohli is widely regarded as one of the greatest modern-day batters, famous for his aggressive playstyle and exceptional chasing record in limited-overs cricket.",
    "Sachin Tendulkar, often called the 'Master Blaster,' holds the record as the highest run-scorer in international cricket history and was the first player to score a hundred international centuries.",
    "MS Dhoni is celebrated as one of cricket's sharpest captains and finest finishers, having led India to victory in all three major ICC white-ball tournaments.",
    "Jasprit Bumrah is known for his unorthodox bowling action, pinpoint yorkers, and ability to dominate batters across all formats of the game.",
    "Ellyse Perry is a legendary Australian all-rounder who became the first cricketer, male or female, to achieve the milestone of 1,000 runs and 100 wickets in T20 Internationals."
]

query = "Who is the greatest cricketer?"

doc_embedding = embeddings.embed_documents(cricketers)
query_embedding = embeddings.embed_query(query)


similarities = cosine_similarity([query_embedding], doc_embedding)
print("Similarities:", similarities)


