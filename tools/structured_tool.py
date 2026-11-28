from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field

class MultiplyInput(BaseModel):
    a: int = Field(description="First Number")
    b: int = Field(description="Second Number")

def multiply(a: int,b: int) -> int:
    return a*b

multiply_tool = StructuredTool.from_function(
    func=multiply,
    name="multiply",
    description="Multiply two numbers",
    args_schema=MultiplyInput
)

result = multiply_tool.invoke({'a':10,'b':20})

print(result)
print(multiply_tool.name)
print(multiply_tool.description)
print(multiply_tool.args)