import random
jackpot = random.randint(1, 100)
counter = 0

number = int(input("Guess a number between 1 and 100: "))

while (number != jackpot):
    if number < jackpot:
        print("Wrong Number! Guess Higher")
    else:
        print("Wrong Number! Guess lower")
    counter += 1
    number = int(input("Guess again: "))

print(f"Congratulations! You've guessed the correct number {jackpot} in {counter + 1} attempts.")