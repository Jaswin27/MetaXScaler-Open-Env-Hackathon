from models import State

# EASY TASK
def task_survive(state: State) -> bool:
    return state.day >= 5


# MEDIUM TASK
def task_earn_money(state: State) -> bool:
    return state.money >= 200


# HARD TASK
def task_balance_life(state: State) -> bool:
    return (
        state.money >= 150 and
        state.happiness >= 50 and
        state.energy >= 30
    )