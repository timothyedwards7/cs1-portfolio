#PlayPig.py
"""
This program is the game of pig.
It lets multiple players play the game of pig together and 
the winner is the one who reached 100 in the fewest rolls.
If someone rolls double sixes they get 24 points instead of 12.
If someone rolls double ones they lose.
"""

import random

def roll_dice(): #generates 2 random integers 1 to 6 then it prints the rolls and returns the points earened
    die1 = random.randrange(1,7)
    die2 = random.randrange(1,7)
    if die1 + die2 != 2 and die1 + die2 != 12:
        print(f"You rolled a {die1} and a {die2}. Points earned: {die1 + die2}")
        return die1 + die2
    elif die1 + die2 == 12:
        print("You rolled a 6 and a 6. Double sixes! Points earned: 24")
        return 24
    else:
        print("You rolled a 1 and a 1. You lose!")
        return -1
    
    
def play_pig(player_name): #runs a players turn until they get to 100, lose, or type stop
    print(player_name + ", it's your turn!")
    roll_again = input("Press ENTER to roll or type STOP:\t")
    points = []
    total = 0
    current_roll = 0
    while roll_again.upper() != "STOP" and total < 100 and current_roll != -1:
        current_roll = roll_dice()
        if current_roll != -1:
            points.append(current_roll)
            total += current_roll
            if total < 100:
                print(f"Your total is {total}.")
                roll_again = input("Press ENTER to roll or type STOP:\t")
            else:
                print(f"Your total is {total}. You reached 100!")
    if total >= 100:
        return points
    else:
        return "N"


#Main Program

#gets the players' names and calls the game function
print("Welcome to PlayPig!")
number_of_players = int(input("How many players?\t"))
players = []
for player_index in range(number_of_players):
    current_name = input(f"Enter player {player_index + 1} name:\t")
    players.append(current_name.upper())
    
#creates one list to store the rolls of every player
print()
roll_points = []
for player in players:
    roll_points += play_pig(player)
    roll_points.append(0)
    count = 0
    number_of_rolls = []
    print()
    
#prints the rolls of each player or "did not win" if they didnt win these rolls get decoded from the list made previously
#also puts the number of rolls for each player in another list
print("RESULTS:")
for player in players:
    current_player_points = []
    duplicate_count = count
    for roll in roll_points:
        if duplicate_count == 0:
            if roll != 0 and roll != "N":
                current_player_points.append(roll)
            else:
                break
        elif roll == 0:
            duplicate_count -= 1
    if len(current_player_points) > 0:
        print(player + f": {current_player_points}")
    else:
        print(player + ": Did not win.")
    number_of_rolls.append(len(current_player_points))
    count += 1
    
#calculates what the smallest number of rolls is among the players
minimum = 35
for player_index in range(number_of_players):
    if number_of_rolls[player_index] < minimum and number_of_rolls[player_index] != 0:
        minimum = number_of_rolls[player_index]

#takes all players that had the minimum number of rolls and puts their list index in a list
winning_indexes = []
for player_index in range(number_of_players):
    if number_of_rolls[player_index] == minimum:
        winning_indexes.append(player_index)
        
#displays all of the winners using the list from before with all the winning indexes
if len(winning_indexes) > 0:
    if len(winning_indexes) == 1:
        print("The winner is " + players[winning_indexes[0]] + f" in {minimum} rolls!")
    else:
        winners = ""
        for i in winning_indexes:
            winners += players[i] + " "
        print("There is a tie! The winners are " + winners + f"in {minimum} rolls!")
else:
    print("No winner this game.")