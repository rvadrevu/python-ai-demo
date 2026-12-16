from pydantic import BaseModel

class Recipe(BaseModel):
    title: str
    calories: int

dal = Recipe(title="Yello Dal", calories=200)

print(dal.title)