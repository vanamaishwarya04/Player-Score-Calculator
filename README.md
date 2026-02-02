# Player Score Calculator

## Description
This Python script demonstrates fundamental programming concepts including user input handling, data type conversion, arithmetic operations, and formatted output.

## Python Code (game_score.py)
```python
# game_score.py

# Input Collection
name = input("Enter the player's name: ")

# Numeric Input Processing
games_played = int(input("Enter the number of games played: "))

# Score Data Entry
total_score = int(input("Enter the total score achieved: "))

# Computation
if games_played > 0:
    average_score = total_score / games_played
else:
    average_score = 0

# Output Display
print(f"\nPlayer: {name}")
print(f"Games Played: {games_played}")
print(f"Total Score: {total_score}")
print(f"Average Score: {average_score:.2f}")
```

## Program Output
Player: Aishu
Games Played: 5
Total Score: 500
Average Score: 100.00
