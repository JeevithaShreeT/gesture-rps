import random

MOVES = ["Rock", "Paper", "Scissors"]

# each move beats the one it points to
BEATS = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper",
}


def computer_pick():
    return random.choice(MOVES)


def decide_winner(player, computer):
    if player == computer:
        return "Draw"
    if BEATS[player] == computer:
        return "You win"
    return "Computer wins"


def new_scores():
    return {"player": 0, "computer": 0, "draws": 0}


def update_scores(scores, result):
    if result == "You win":
        scores["player"] += 1
    elif result == "Computer wins":
        scores["computer"] += 1
    else:
        scores["draws"] += 1


def play_round(player_move, scores):
    computer = computer_pick()
    result = decide_winner(player_move, computer)
    update_scores(scores, result)
    return computer, result


# ---------- quick keyboard test ----------
if __name__ == "__main__":
    keys = {"r": "Rock", "p": "Paper", "s": "Scissors"}
    scores = new_scores()

    print("Type r, p or s to play. Type q to quit.")
    while True:
        choice = input("> ").strip().lower()
        if choice == "q":
            break
        if choice not in keys:
            print("Please type r, p, s or q")
            continue

        computer, result = play_round(keys[choice], scores)
        print("You:", keys[choice], "| Computer:", computer, "->", result)
        print("Score:", scores)