# Our football team has finished the championship. Our team's match results are recorded in a collection of strings. Each match is represented by a string in the format x:y, where x is our team and y is our opponents score. The rules to calculate score is 

# If x > y: 3 points

# If x < y: 0 point

# If x = y: 1 point

# We need to write a function that takes this collection and returns the number of points our team (x) got in the championship by the rules given above.

# Upload a single python file with the solution. The file should only contain this problem solution.




def score_calc(games):
    total = 0
    for game in games:
        x_team,y_team = game.split(":")
        x_score,y_score = int(x_team),int(y_team)

        if x_score > y_score:
            total += 3
        elif x_score == y_score:
            total += 1
    return total

matches = ["3:1", "2:2", "0:1", "4:0", "1:1"]
print(score_calc(matches))