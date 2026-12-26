import random

# pick a random number from 1 to 25
number = random.randint(1, 25)

# give the user up to 5 guesses
for attempt in range(5):
    guess = int(input("Guess a number from 1 to 25: "))

    if guess == number:
        print("Correct! You guessed it.")
        break
    elif guess < number:
        print("Too low.")
    else:
        print("Too high.")
else:
    print("Sorry, you ran out of guesses. The number was", number)
