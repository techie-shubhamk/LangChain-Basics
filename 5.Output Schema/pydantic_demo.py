from pydantic import BaseModel
from typing import TypedDict,Optional


""" 
with pydantic, we can enforce type validation and 
constraints on the data, ensuring that the input adheres to the 
specified schema. In this case, 
the OutputSchema class requires the 'name' field to be a string, 
and any input that does not meet this requirement will raise a 
validation error. On the other hand, the OutputSchemaTypedDict allows 
for more flexibility in the input types, as it does not enforce strict 
type checking.
"""


class OutputSchema(BaseModel):
    name : str = "Default Name" # default value is optional like functions
    age  : Optional[int] = None # Optional field with default value None
    
class OutputSchemaTypedDict(TypedDict):
    name : str

my_name = {"name": "Shubham"}
my_name_1 = {"name": 123}

my_name_model = OutputSchemaTypedDict(**my_name)
print(my_name_model)

my_name_model = OutputSchemaTypedDict(**my_name_1)
print(my_name_model)

#output:
#{'name': 'Shubham'}
# {'name': 123}

my_name_model = OutputSchema(**my_name)
print(my_name_model)

my_name_model = OutputSchema(**my_name_1)
print(my_name_model)

# Output:
# name='Shubham'
# my_name_model = OutputSchema(**my_name_1)
# Input should be a valid string [type=string_type, input_value=123, input_type=int]


my_name = {"name": "Shubham", "age": 25}
my_name_model = OutputSchema(**my_name)
print(my_name_model)
#name='Shubham' age=25

my_name = {"name": "Shubham"}
my_name_model = OutputSchema(**my_name)
print(my_name_model)
# name='Shubham' age=None