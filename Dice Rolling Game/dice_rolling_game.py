#Dice Rolling Game
import random

no_of_die_rolls = int(input("How many times do you want to roll the dice? "))
count = 0

while True:
    if count < no_of_die_rolls:
        user_input = input("Roll the dice? (y/n): ").lower()
        if user_input == "y":
            # num1 = random.randint(1, 6)
            # num2 = random.randint(1, 6)
            dice_pair =(random.randint(1, 6), random.randint(1, 6))
            print(dice_pair)
            count += 1
    
        elif user_input == "n":
            print("Thank you for playing!")
            break
        
        else:
            print("Invalid choice!")

    else:
        print(f"Your limit has exceeded. You have rolled {count} no of times this session. Thanks for playing!")
        break

