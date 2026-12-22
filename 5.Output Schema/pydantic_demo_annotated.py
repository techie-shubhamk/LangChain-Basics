from pydantic import BaseModel, Field
from typing import List, Optional

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

class OutputSchema(BaseModel):
    title: str = Field(description="The title of the output.")
    summary: str = Field(description="A concise summary of the statement provided.")
    keywords: List[str] = Field(description="A list of relevant keywords extracted from the statement.")
    sentiment: Optional[str] = Field(None, description="The sentiment of the statement, either 'positive', 'negative', or 'neutral'.")
    name: Optional[str] = Field(None, description="The name of the person or entity mentioned in the statement, if any.")


statement = """Oh, brilliant—nothing says
"premium service" quite like waiting forty minutes on hold
only to get disconnected right before speaking to an agent.
Truly a masterclass in how to waste a customer's afternoon."""



load_dotenv()
model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2, max_tokens=200)

structured_model = model.with_structured_output(OutputSchema)
result = structured_model.invoke(statement)

# print(dict(result))


for field_name, field_value in dict(result).items():
    print(f"{field_name}: {field_value}")   


"""title: Customer Service Frustration
summary: The statement expresses frustration with poor customer service, highlighting a long wait time and disconnection before speaking to an agent.
keywords: ['customer service', 'waiting on hold', 'disconnected call', 'frustration', 'premium service']
sentiment: negative
name: None"""
