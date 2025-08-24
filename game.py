import random

item_choices = ["rock", "paper", "scissor"]

user_score = 0
comp_score = 0
rounds = 5

print(" Welcome to Rock Paper Scissors Game ")
print(f"Game will be played for {rounds} rounds. Let's start!\n")

round_no = 1
while round_no <= rounds:
    print(f"--- Round {round_no} ---")

    
    user_choices = input("Enter your move = Rock, paper, scissor: ").lower()

    comp_choices = random.choice(item_choices)
    print(f"User choice = {user_choices}, Computer choice = {comp_choices}")

    
    if user_choices == comp_choices:
        print("Both chose same, match is a tie!")
    elif user_choices == "rock":
        if comp_choices == "paper":
            print(" Paper covers Rock → Computer wins this round!")
            comp_score += 1
        else:
            print(" Rock smashes Scissor → You win this round!")
            user_score += 1
    elif user_choices == "paper":
        if comp_choices == "scissor":
            print(" Scissor cuts Paper → Computer wins this round!")
            comp_score += 1
        else:
            print(" Paper covers Rock → You win this round!")
            user_score += 1
    elif user_choices == "scissor":
        if comp_choices == "paper":
            print(" Scissor cuts Paper → You win this round!")
            user_score += 1
        else:
            print(" Rock smashes Scissor → Computer wins this round!")
            comp_score += 1

    print(f" Score -> You: {user_score} | Computer: {comp_score}\n")
    round_no += 1


print("Final Result ")
if user_score > comp_score:
    print(f" Congratulations! You win the game by {user_score} - {comp_score}")
elif user_score < comp_score:
    print(f" Computer won the game by {comp_score} - {user_score}")
else:
    print(f" It's a Draw! Final Score {user_score} - {comp_score}")
