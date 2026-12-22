from typing import TypedDict,Annotated,Optional
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


class output_schema(TypedDict):
    # Annotated fields provide additional context or descriptions 
    # for the expected output.

    title: str
    summary: Annotated[str, "A concise summary of the statement provided."]
    keywords: Annotated[list[str], "A list of relevant keywords extracted from the statement."]
    sentiment: Optional[Annotated[str, "The sentiment of the statement, either 'positive', 'negative', or 'neutral'"]]
    name : Optional[Annotated[str, "The name of the person or entity mentioned in the statement, if any."]]


statement  = """Oh, brilliant—nothing says 
"premium service" quite like waiting forty minutes on hold 
only to get disconnected right before speaking to an agent. 
Truly a masterclass in how to waste a customer's afternoon."""


model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2 , max_tokens=200)

structured_model = model.with_structured_output(output_schema)

result = structured_model.invoke(statement)
print(result)