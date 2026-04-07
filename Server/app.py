from fastapi import FastAPI
from env import LifeEnv
from models import Action

app = FastAPI()

env = LifeEnv()

# RESET
@app.post("/reset")
def reset():
    state = env.reset()
    return state

# STEP
@app.post("/step")
def step(action: Action):
    result = env.step(action)
    return result

# GET STATE
@app.get("/state")
def get_state():
    return env.get_state()

import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)