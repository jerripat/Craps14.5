import sqlite3
import random

conn = sqlite3.connect("casino.db")
c = conn.cursor()

game_point = None


def roll_dice():
    die1 = random.randint(1, 6)
    die2 = random.randint(1, 6)
    score = die1 + die2
    return score, die1, die2


def update_point_table(point):
    c.execute("UPDATE point SET point = ? WHERE id = 1", (point,))
    conn.commit()
    return point


def come_out_roll():
    """
    Returns:
      - True if win on come-out
      - False if lose on come-out
      - int (the point) if a point is established
    """
    score, die1, die2 = roll_dice()
    print(f"You rolled {die1} and {die2}. Total: {score}")

    if score in (7, 11):
        print("Natural! You win!")
        return True
    elif score in (2, 3, 12):
        print("Craps! You lose!")
        return False
    else:
        global game_point
        game_point = update_point_table(score)
        print(f"Point is set to {game_point}")
        return game_point


def point_roll(point):
    """
    Keep rolling until:
      - roll == point => win
      - roll == 7 => lose
    """
    while True:
        score, die1, die2 = roll_dice()
        print(f"You rolled {die1} and {die2}. Total: {score}")

        if score == 7:
            print("Seven out! You lose.")
            return False
        if score == point:
            print(f"You hit the point ({point})! You win!")
            return True


def play_round():
    result = come_out_roll()

    # Win/lose immediately
    if result is True:
        return True
    if result is False:
        return False

    # Otherwise, result is the point (an int)
    return point_roll(result)


if __name__ == "__main__":
    while True:
        won = play_round()
        ans = input("Play again? (Y/N): ").strip().lower()
        if ans != "y":
            print("Thanks for playing!")
            break

    conn.close()
