import random

MAX_SCORE = 50

def roll():
    MIN = 1
    MAX = 6
    rolled_number = random.randint(MIN, MAX)
    return rolled_number

def players():
    MIN = 2
    MAX = 4
    while True:
        no_of_players = input(f"Enter the number of players({MIN} & {MAX}): ")
        if no_of_players.isdigit():
            no_of_players = int(no_of_players)
            if (MIN <= no_of_players <= MAX):
                break
            else :
                print(f"number of player must be between {MIN} and {MAX}")
        else :
            print("invalid choice")
    return no_of_players

players = players()
score_of_players = [0 for _ in range(players)]

while max(score_of_players) < MAX_SCORE:
    for player in range(players):
        print(f"player {player+1} turn | cuurent score: {score_of_players[player]}")
        current_score = 0
        while True:
            play = input("wold you like to roll (y/n)").lower()
            if play != "y":
                break
            rolled_number = roll()
            if rolled_number == 1:
                print("you rolled 1, Turn down")
                current_score = 0
                break
            else :
                current_score += rolled_number
                print(f"you rolled: {rolled_number}")
            print(f"your score: {current_score}")
        score_of_players[player]+=current_score
        print(f"your total score: {score_of_players[player]}\n")
winner = score_of_players.index(max(score_of_players))
print(f"winner: player {winner+1}")

