# Topic 3 - Number guessing game with limited tries

import random

secret = random.randint(1, 50)
max_tries = 6

print("I am thinking of a number between 1 and 50.")
print(f"You have {max_tries} tries.")

for attempt in range(1, max_tries + 1):
    guess = input(f"Try {attempt}: ").strip()

    if not guess.isdigit():
        print("That's not a number (this still uses a try)")
        continue

    guess = int(guess)

    if guess == secret:
        print(f"Correct! You got it in {attempt} tries.")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")
else:
    # for...else: this part runs only when the loop finished WITHOUT break
    print(f"Out of tries. The number was {secret}.")
