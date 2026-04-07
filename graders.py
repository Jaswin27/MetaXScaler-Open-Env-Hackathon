from models import State

# EASY GRADER
def grade_survive(state: State) -> float:
    return min(state.day / 5, 1.0)


# MEDIUM GRADER
def grade_money(state: State) -> float:
    return min(state.money / 200, 1.0)


# HARD GRADER (IMPORTANT — balanced scoring)
def grade_balance(state: State) -> float:
    money_score = min(state.money / 150, 1.0)
    happiness_score = min(state.happiness / 50, 1.0)
    energy_score = min(state.energy / 30, 1.0)

    return (money_score + happiness_score + energy_score) / 3