# from art import logo 
from art import logo
import random

EASY_LIVES = 10
DIFFICULT_LIVES = 5



def set_difficulty():
    """Sets difficulty and returns the lives as selected"""
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if difficulty == "easy":
        return EASY_LIVES
    else:
        return DIFFICULT_LIVES
    
def check_answer(u_guess, answer, turns):
    """Checks the answer and returns if it is high, low or correct"""
    if u_guess > answer:
        print("Too High!!")
        return turns - 1
    elif u_guess < answer:
        print("Too Low!!")
        return turns - 1
    else: 
        print(f"You got it! The answer was {answer}")

def start_game():
    """Starts the game"""
    print(logo)
    random_number = random.randint(1, 100)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"Pssst, the correct answer is {random_number}")
    lives = set_difficulty()

    guess = 0

    while guess != random_number:
        print(f"You have {lives} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        lives = check_answer(guess, random_number, lives)

        if lives == 0:
            print("You've run out of guesses, you lose.")
            return
        elif guess != random_number:
            print("Guess again.")

start_game()
