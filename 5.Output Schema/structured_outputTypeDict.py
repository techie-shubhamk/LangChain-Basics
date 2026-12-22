from typing import TypedDict
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


class output_schema(TypedDict):
    title: str
    summary: str
    keywords: list[str]



# model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2 , max_tokens=200)
# query = "Summarize the research paper titled 'Attention Is All You Need' with the following specifications: Explanation Style: Beginner-Friendly, Explanation Length: Short (1-2 paragraphs), Include relevant mathematical equations if present in the paper, Explain the mathematical concepts using simple, intuitive code snippets where applicable, Use relatable analogies to simplify complex ideas. If certain information is not available in the paper, respond with: 'Insufficient information available' instead of guessing. Ensure the summary is clear, accurate, and aligned with the provided style and length."
# result = model.invoke(query)
# print(f"Response: {result.content}")



statement  = """Oh, brilliant—nothing says 
"premium service" quite like waiting forty minutes on hold 
only to get disconnected right before speaking to an agent. 
Truly a masterclass in how to waste a customer's afternoon."""


model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2 , max_tokens=200)

structured_model = model.with_structured_output(output_schema)

result = structured_model.invoke(statement)
print(result)