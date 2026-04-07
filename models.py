from pydantic import BaseModel
from typing import List

# State of the environment
class State(BaseModel):
    energy: int
    money: int
    happiness: int
    day: int


# Action taken by agent
class Action(BaseModel):
    type: str   # "work", "rest", "study"


# Result after step()
class StepResult(BaseModel):
    state: State
    reward: float
    done: bool