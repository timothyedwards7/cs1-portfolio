#NBAProspects.py

"""
This program will evalute a basketball player based on their position and statistics.
"""

def guard_eval(points,assists,tppercent): #this function takes the player's statistics as inputs and outputs the result for guard
    if points >= 18:
        if assists >= 6:
            if tppercent >= 38:
                return "LOTTERY PICK"
            if tppercent < 38:
                return "FIRST-ROUND PROSPECT"
        if assists < 6:
            return "SCORING SPECIALIST"
    if points < 18:
        if assists >= 7:
            return "PASS-FIRST PROSPECT"
        if assists < 7:
            return "NEEDS MORE DEVELOPMENT"
        
        
def forward_eval(points,rebounds,fgpercent): #this function takes the player's statistics as inputs and outputs the result for forward
    if points >= 15:
        if rebounds >= 7:
            if fgpercent >= 50:
                return "LOTTERY PICK"
            if fgpercent < 50:
                return "FIRST-ROUND PROSPECT"
        if rebounds < 7:
            return "OFFENSIVE SPECIALIST"
    if points < 15:
        if rebounds >= 9:
            return "DEFENSIVE/REBOUNDING PROSPECT"
        if rebounds < 9:
            return "NEEDS MORE DEVELOPMENT"
        

def center_eval(rebounds,blocks,fgpercent): #this function takes the player's statistics as inputs and outputs the result for center
    if rebounds >= 10:
        if blocks >= 2:
            if fgpercent >= 55:
                return "LOTTERY PICK"
            if fgpercent < 55:
                return "FIRST-ROUND PROSPECT"
        if blocks < 2:
            return "STRONG REBOUNDING PROSPECT"
    if rebounds < 10:
        if blocks >= 2.5:
            return "DEFENSIVE SPECIALIST"
        if blocks < 2.5:
            return "NEEDS MORE DEVELOPMENT"
        

print("Welcome to the NBA Draft Prospect Evaluator!")
position = input("Enter the players position (guard, forward, or center): ")
position = position.lower()

#These if statements take the player position grabs the right statistics and exacutes the correct evaluation
if position == "guard":
    points = float(input("Enter points per game: "))
    assists = float(input("Enter assists per game: "))
    tppercent = float(input("Enter three-point percentage: "))
    result = guard_eval(points,assists,tppercent)
    
if position == "forward":
    points = float(input("Enter points per game: "))
    rebounds = float(input("Enter rebounds per game: "))
    fgpercent = float(input("Enter feild-goal percentage: "))
    result = forward_eval(points,rebounds,fgpercent)
    
if position == "center":
    rebounds = float(input("Enter rebounds per game: "))
    blocks = float(input("Enter blocks per game: "))
    fgpercent = float(input("Enter feild-goal percentage: "))
    result = center_eval(rebounds,blocks,fgpercent)

print("SCOUTING RESULT: " + result)