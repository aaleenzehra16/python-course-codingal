import random
while True:
    user_action=input("Enter rock, paper or scissors")
    possible_actions=["rock","paper","scissors"]
    computer_action=random.choice(possible_actions)
    print(f"user action is{user_action} computer action is{computer_action}")
    if user_action == computer_action:
        print("its a tie!")
    elif user_action == "rock":
        if computer_action == "scissors":
            print("user wins")
        else:
            print("computer wins")
    elif user_action == "paper":
        if computer_action == "rock":
            print("user wins!")
        else:
            print("computer wins!")
    elif user_action == "scissors":
        if computer_action == "paper":
            print("user wins!")
        else:
            print("computer wins!")
    play_again=input("do you want to play again?- y or n")
    if play_again != "y":
        break