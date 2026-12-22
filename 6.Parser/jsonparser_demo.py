from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate


from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

json_parser = JsonOutputParser()

prompt_template = PromptTemplate(
    template="give me 2 bulletpoint on {topic} {format_instruction}",
    input_variables=['topic'],
    partial_variables={'format_instruction': json_parser.get_format_instructions()}
    )

# print(prompt_template)

# prompt = prompt_template.format()
# print(prompt)

model = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.2, max_tokens=200)

# result = model.invoke(prompt)

# # print(result)
# # 
# final_output = json_parser.parse(result.content)

# print(final_output)

chain = prompt_template | model | json_parser 

chain_result = chain.invoke({'topic': 'Black Hole'})

print(chain_result)





