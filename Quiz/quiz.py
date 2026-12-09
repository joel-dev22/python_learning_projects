#Quiz Game

############## NEXT TASK #####################
## At the end, list only the questions the user got wrong, each with their answer and the correct answer. ##
##############################################




import json
import random

def json_data():
    with open("quiz.json", "r") as f:
        data = json.load(f)
        return data

data = json_data()
wrong_ques = []

continuePlaying = True
while continuePlaying:
    for question in (data['Questions']):
        score = 0
        que_no = 0
        random_no = random.sample(range(0, len(data["Questions"])), len(data["Questions"]))
        for num in random_no:
            q = data["Questions"][num]
            print(f'Question {que_no+1}. {q["Question"]}')
            options = list(q['options'].values())
            random.shuffle(options)
            q['options'] = dict(zip(sorted(q['options']), options))
            for key, val in q['options'].items():
                print(f"{key}. {val}")

            while True:
                user_ans = input("Your answer: ").lower().strip()
                if user_ans not in q['options'].keys():
                    print(f"Please enter a valid choice: {'/'.join(q['options'])} ")
                    continue
                
                if q['options'][user_ans] == q['ans']:
                    print('Correct Answer!')
                    score += 1
                    que_no += 1
                else:
                    print("Wrong Answer.")
                    print(f"Correct answer was {q['ans']}")
                    mistake_info = {}
                    mistake_info['Question'] = q['Question']
                    mistake_info['user_choice'] = q['options'][user_ans]
                    mistake_info['correct_ans'] = q['ans']
                    wrong_ques.append(mistake_info)
                    que_no += 1
                break
        break

    print(f"Your final score: {score}/{len(data['Questions'])} and final percentage - {round((score/len(data['Questions'])) * 100)}%")

    if len(wrong_ques):
        print("Given below are the mistakes you have made. Hope this infomation helps.")
        for item in wrong_ques:
            print(f"Question: {item['Question']}\nUser choice: {item['user_choice']}\nCorrect answer: {item['correct_ans']}\n\n\n")
    else:
        print("You have made all questions right. Congratulations!!")

    wrong_ques = []
    
    while True:
        user_continue_play = input("Play again? (y/n): ").lower().strip()
        if user_continue_play in ['y', 'n']:
            break
        print("Please enter a valid input")

    if user_continue_play == 'n':
        print("Thanks for playing the game.")
        break


        






# import json

# questions_bank = {
#     "Question 1": [
#         {"Question_no": 1, "Question": "What is the capital of France? ",
#          "ans": 'Paris', "options": {'a': 'Paris', 'b': 'London', 'c': 'Rome'}},
#         # ... more questions
#     ]
# }

# # Save to a file; json.dump writes the correct double quotes
# with open("questions.json", "w") as f:
#     json.dump(questions_bank, f, indent=4)

# # Read it back later
# with open("questions.json", "r") as f:
#     data = json.load(f)




# When the user gets a question wrong, tell them what the correct answer was.
# Rewrite the main loop as a for loop so you no longer need que_no = 1 or que_no += 1. The question number should still start at 1.
# Make the questions come out in a different order every time the quiz runs.
# At the end, show the score as a percentage along with the fraction, rounded to a whole number (for example, 2/3 shows as 67%).
# Add two new questions to the JSON file, one of them with four options (a–d). Check that the quiz still works without changing the code.
# After the final score, ask "Play again? (y/n)". If the user types y, restart the quiz with the score reset.
# Make the options appear in a random order for each question while still checking the answer correctly. The letters should stay a, b, c in order.
# At the end, list only the questions the user got wrong, each with their answer and the correct answer.