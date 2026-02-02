# game_score.py

name = input("Enter the player's name: ")
games_played = int(input("Enter the number of games played: "))
total_score = int(input("Enter the total score achieved: "))

if games_played > 0:
    average_score = total_score / games_played
else:
    average_score = 0

print(f"\nPlayer: {name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score}")