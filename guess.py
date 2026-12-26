import random

# pick a random number from 1 to 10
number = random.randint(1, 10)

# ask the user for one guess
guess = int(input("Guess a number from 1 to 10: "))

# tell them if they were right
if guess == number:
    print("Correct! You guessed it.")
else:
    print("Sorry, that was not it. The number was", number)
