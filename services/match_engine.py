import random

def simulate_match(overall: int, opponent_overall: int = 72) -> dict:
    diff = overall - opponent_overall
    win_prob = max(0.15, min(0.85, 0.5 + diff * 0.02))
    won = random.random() < win_prob
    our_goals = random.randint(2, 5) if won else random.randint(0, 3)
    opp_goals = random.randint(0, our_goals - 1) if won else random.randint(our_goals + 1, 5)
    reward = 250 if won else 90
    return {
        "won": won,
        "score": f"{our_goals}:{opp_goals}",
        "reward": reward,
    }
