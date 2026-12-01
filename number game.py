import random
playing=True
number=str(random.randint(0,9))
print("Guess the secret number")
print("enter any number from 0 to 9")

while playing:
    guess=input("enter any number from 0 to 9")
    if number == guess:
        print("congrats! you won")
        print("the secret number was",number)
        break
    else:
        print("try again!")