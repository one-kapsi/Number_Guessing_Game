import random

print("---Welcome to the guessing game!---")
print("Rules: Select difficulty level:")
print("1) Easy - 10 chances")
print("2) Medium - 5 chances")
print("3) Hard - 1 chance")
print("---Select number between 1 and 100---")
print("---When you guess correctly you win!---")

while True:
    random_number = random.randint(1, 100)
    try:
        difficulty = int(input("Enter your difficulty level: "))
    except ValueError:
        difficulty =0
    if difficulty == 1:
        chances = 10
    elif difficulty == 2:
        chances = 5
    elif difficulty == 3:
        chances = 1
    else:
        print("Invalid input! Setting difficulty to 'Medium'")
        chances = 5
    print(f"You have {chances} chances")
    attempts = 0

    while chances > 0:
        try:
            user_guess = int(input("Enter your guess: "))
        except ValueError:
            print("enter valid number between 1 and 100")
            continue
        attempts +=1
        if user_guess == random_number:
            print("You guessed correctly!")
            break
        if user_guess > random_number:
            print("You guessed too high!")
            chances -=1
            print (f"You have {chances} chances")
        if user_guess < random_number:
            print("You guessed too low!")
            chances -=1
            print (f"You have {chances} chances")

    if chances == 0:
        print(f"GAME OVER! Correct number was {random_number}")
    play_again = input("Would you like to play again? (y/n): ").lower()
    if play_again == "n":
        exit()
    if play_again == "y":
        continue





