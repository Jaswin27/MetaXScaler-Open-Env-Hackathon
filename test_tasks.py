from env import LifeEnv
from models import Action
from graders import grade_survive, grade_money, grade_balance

env = LifeEnv()
env.reset()

for _ in range(5):
    env.step(Action(type="work"))

state = env.get_state()

print("Survive Score:", grade_survive(state))
print("Money Score:", grade_money(state))
print("Balance Score:", grade_balance(state))