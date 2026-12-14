from pydantic import BaseModel, ConfigDict, Field
from datetime import date

#from tutorial
class HabitBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    frequency: int = Field(gt=0, le=10)

class HabitCreate(HabitBase): #POST Request
    model_config = ConfigDict(from_attributes=True)
    pass

class HabitResponse(HabitBase): #Response Template
    model_config = ConfigDict(from_attributes=True)

    id: int
    start_date: date

