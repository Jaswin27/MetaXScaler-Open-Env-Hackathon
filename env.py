from models import State, Action, StepResult


class LifeEnv:

    def __init__(self):
        self.state = None

    # RESET ENVIRONMENT
    def reset(self):
        self.state = State(
            energy=100,
            money=0,
            happiness=50,
            day=1
        )
        return self.state

    # STEP FUNCTION (MOST IMPORTANT)
    def step(self, action: Action) -> StepResult:

        if action.type == "work":
            self.state.money += 50
            self.state.energy -= 20
            self.state.happiness -= 5

        elif action.type == "rest":
            self.state.energy += 30
            self.state.happiness += 10

        elif action.type == "study":
            self.state.energy -= 10
            self.state.happiness -= 2
            self.state.money += 10  # future benefit

        # increase day
        self.state.day += 1

        # reward function (IMPORTANT)
        reward = (
            self.state.money * 0.1 +
            self.state.happiness * 0.5 +
            self.state.energy * 0.2
        )

        # done condition
        done = self.state.day > 10 or self.state.energy <= 0

        return StepResult(
            state=self.state,
            reward=reward,
            done=done
        )

    # GET CURRENT STATE
    def get_state(self):
        return self.state