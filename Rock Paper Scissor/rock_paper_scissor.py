#Rock Per Scissor Game
#1. Get the choice from the user - rock, paper or scissor
#2. Get the choice from the computer.
#3. Decide the winner: tie or user wins or computer wins
#4. Ask the user whether to continue playing.


import random

user_round_wins = 0
computer_round_wins = 0


user_match_wins = 0
computer_match_wins = 0

while True:
    users_choice = input("Rock, paper or scissors? (r/p/s): ").lower()


    if users_choice not in ['r', 'p', 's']:
        print("Enter a valid choice: 'r', 's', 'p'.")
        continue

    print(f"You chose {users_choice}")

    pythons_choice = random.choice(['r', 'p', 's'])
    print(f"Computer chose {pythons_choice}")


    if users_choice == pythons_choice:
        print("It's a tie. No point for anybody.")
    elif users_choice == 'r' and pythons_choice == 's':
        print("You Won") 
        user_round_wins += 1
    elif users_choice == 'r' and pythons_choice == 'p':
        print("You Lose")
        computer_round_wins += 1
    elif users_choice == 's' and pythons_choice == 'p':
        print("You Won") 
        user_round_wins += 1
    elif users_choice == 's' and pythons_choice == 'r':
        print("You Lose")
        computer_round_wins += 1
    elif users_choice == 'p' and pythons_choice == 's':
        print("You Lose")
        computer_round_wins += 1
    elif users_choice == 'p' and pythons_choice == 'r':
        print("You Won") 
        user_round_wins += 1     

    print("Computer's score: ", computer_round_wins)
    print("User's score: ", user_round_wins)

    if computer_round_wins >= 3:
        computer_match_wins += 1
        user_round_wins = 0
        computer_round_wins = 0
        print("Computer is the overall winner!\n")
        
    elif user_round_wins >= 3:
        user_match_wins += 1
        user_round_wins = 0
        computer_round_wins = 0
        print("You are the overall winner!\n")
    

    continue_playing = input("Continue? (y/n): ").lower()

    if continue_playing != 'y':
        print(f"No of time computer won overall: {computer_match_wins}\nNo of time User won overall: {user_match_wins}")
        print("Thanks for playing!")
        break

