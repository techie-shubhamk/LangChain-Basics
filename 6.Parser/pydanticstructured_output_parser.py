from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

from pydantic import BaseModel, Field
from typing import Optional



class person(BaseModel):
    
    """
    schema using pydantic Base Model 

    """
    name : str = Field(description= "Name of the Persion")
    city : str = Field(description="City of the person where is he belongs to")
    age : int = Field(gt=17, description= "age of the person")
    religion : Optional[str] = Field(None, description= "religion of the person")


parser = PydanticOutputParser(pydantic_object=person)

template = PromptTemplate(
    template= "Generate name, city, age and {religion} of a fictional person from {place} \n {format_instruction}",
    input_variables= ['religion','place'],
    partial_variables= {'format_instruction' : parser.get_format_instructions()},
    validate_template= False
)

prompt = template.invoke({'religion': "Hindu", 'place': 'America'})
print("Prompt: \n", prompt)

load_dotenv()
model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.5, max_tokens=200)
result = model.invoke(prompt)
print("result \n",result)


final_result = parser.parse(result.content)
print("final_result \n", final_result)


chain_parser = template | model | parser
chain_result = chain_parser.invoke({'religion': "Hindu", 'place': 'America'})
print("chain_result \n", chain_result)


####

structured_model = model.with_structured_output(person)

# structured_result = structured_model.invoke(prompt)
chain = template|structured_model

# structured_result = chain.invoke(prompt)
structured_result = chain.invoke({'religion': "Hindu", 'place': 'America'})

print("structured_result", structured_result)

