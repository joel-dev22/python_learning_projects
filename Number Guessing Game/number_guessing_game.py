import random

high_score = 7

while True:
    random_num = random.randint(1, 100)
    print(random_num)
    no_of_guess = 0
    user_won = False


    while no_of_guess < 6:
        user_input = int(input("Enter your guess: "))
        no_of_guess += 1

        if user_input < random_num:
            print("Too low.")
        elif user_input > random_num:
            print("Too high")
        else:
            user_won = True
            print(f"Congratulation! You have won. You guessed the correct number in {no_of_guess} guesses.")
            break

    if user_won:
        if no_of_guess < high_score:
            high_score = no_of_guess
            print(f"New high score: {high_score}")
    else:
        print(f"Sorry, your attempts are over. The Correct number was {random_num}")

    if high_score < 7:
        print(f"Your best score: {high_score}")
    else:
        print("No best score yet.")

    play_again = input("Play again? y/n").lower()
    if play_again != 'y':
        print("Thanks for playing the Number Guessing Game.")
        break