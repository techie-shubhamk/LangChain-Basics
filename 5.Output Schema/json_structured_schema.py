from typing import TypedDict, Annotated, Optional
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()


schema = {
  "name": "review_analysis",
  "strict": True,
  "schema": {
    "type": "object",
    "properties": {
      "sentiment": {
        "type": "string",
        "enum": ["positive", "negative", "neutral"],
        "description": "Overall tone of the text."
      },
      "confidence": {
        "type": "number",
        "description": "Confidence score between 0.0 and 1.0."
      },
      "key_points": {
        "type": "array",
        "items": {
          "type": "string"
        },
        "description": "Main takeaways extracted from the input."
      }
    },
    "required": ["sentiment", "confidence", "key_points"],
    "additionalProperties": False
  }
}

statement = """Oh, brilliant—nothing says
"premium service" quite like waiting forty minutes on hold
only to get disconnected right before speaking to an agent.
Truly a masterclass in how to waste a customer's afternoon."""


openai_model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2, max_tokens=200)

openai_model_with_schema = openai_model.with_structured_output(schema)

result = openai_model_with_schema.invoke([("user", statement)])