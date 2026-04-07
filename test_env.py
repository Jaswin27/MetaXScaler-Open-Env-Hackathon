from env import LifeEnv
from models import Action

env = LifeEnv()

state = env.reset()
print("Initial:", state)

for i in range(5):
    action = Action(type="work")
    result = env.step(action)

    print("Step:", i+1)
    print("State:", result.state)
    print("Reward:", result.reward)
    print("Done:", result.done)