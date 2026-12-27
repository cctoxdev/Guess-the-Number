import random
import time
from datetime import datetime


def get_number_to_guess(number_to_guess):
    if 1 <= number_to_guess <= 100:
        print("Range of the number to guess is 1-100")
    elif 100 <= number_to_guess <= 200:
        print("Range of the number to guess is 100-200")
    elif 200 <= number_to_guess <= 300:
        print("Range of the number to guess is 200-300")
    elif 300 <= number_to_guess <= 400:
        print("Range of the number to guess is 300-400")
    elif 400 <= number_to_guess <= 500:
        print("Range of the number to guess is 400-500")
    elif 500 <= number_to_guess <= 600:
        print("Range of the number to guess is 500-600")
    elif 600 <= number_to_guess <= 700:
        print("Range of the number to guess is 600-700")
    elif 700 <= number_to_guess <= 800:
        print("Range of the number to guess is 700-800")
    elif 800 <= number_to_guess <= 900:
        print("Range of the number to guess is 800-900")
    elif 900 <= number_to_guess <= 1000:
        print("Range og the number to guess is 900-1000")
    else:
        print("Number is out of range 1-1000")
    
while True:

    try:
        number_to_guess = random.randint(1, 1000)
        time.sleep(2)
        get_number_to_guess(number_to_guess)

        print("\nGuess the Number")
        user_guess = input("Gues a number between 1 & 1000: ")

        if int(user_guess) == number_to_guess:
            print("You guessed the...")
            time.sleep(3)
            print("The right number")
            break
        else:
            print("You entered the...")
            time.sleep(3)
            print(f"Wrong Number! The correct number was {number_to_guess}")
    except ValueError as e:
        print(f"Invalid Input! {user_guess} is not a integer.")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M-%p")
        with open("invalid_inputs.txt", "a") as file:
            file.write(f"[{timestamp}] ValueError on input: {user_guess}\n")
