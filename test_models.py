from models import State, Action, StepResult

s = State(energy=100, money=0, happiness=50, day=1)
a = Action(type="work")

print(s)
print(a)