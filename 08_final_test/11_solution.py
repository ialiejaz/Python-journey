# Your task is to create a program which will play Rock Paper Scissors with the user. 
# Take input from the user for his/her selection like scissors/rock/paper. 
# Program should select randomly rock/paper/scissors. 
# Output should be indicating who won the user or computer. 



import random

def game() -> None:

    choices = ["rock","paper","scissors"]
    win_againt = {
        "rock":"scissors",
        "paper":"rock",
        "scissors":"paper"
    }

    user_choice = input("Enter your move: ")
    if user_choice not in choices:
        print("Invalid choice Select valid move only!")
        return

    computer_choice = random.choice(choices)
    print(f"Computer choice: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a tie!")
    elif win_againt[user_choice] == computer_choice:
        print("You won!")
    else:
        print("Computer Wins!")
        
game()

