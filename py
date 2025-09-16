import random

print("welcome to number guessing game")

number = random.randint(1, 10)

guess = 0
attempts = 0

while guess != number:
    guess = int(input("Guess a number between 1 and 10: "))
    attempts += 1
    
    if guess < number:
        print("Oops! That's a little too low. try once more!")
    elif guess > number:
        print("Oops! That's a little too High. try once more!.")

    if abs(guess - number) <=2 and guess != number:
        print("almost there! just a bit off.")

print("CONGRATULATIONS!You guessed it!")
