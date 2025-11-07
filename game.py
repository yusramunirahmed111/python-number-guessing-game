
import random
import os

# ANSI escape codes for colors
class colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_difficulty():
    while True:
        try:
            level = int(input("Choose a difficulty level (1-Easy, 2-Medium, 3-Hard): "))
            if level == 1:
                return 100
            elif level == 2:
                return 500
            elif level == 3:
                return 1000
            else:
                print(f"{colors.WARNING}Invalid level. Please choose between 1 and 3.{colors.ENDC}")
        except ValueError:
            print(f"{colors.FAIL}Invalid input. Please enter a number.{colors.ENDC}")

def play_game(max_number):
    low = 1
    high = max_number
    feedback = ''
    guesses = 0

    print(f"\nThink of a number between 1 and {max_number}, and I will try to guess it.")
    
    while feedback != 'c':
        if low > high:
            print(f"{colors.FAIL}Something went wrong! You might have given me wrong feedback.{colors.ENDC}")
            return

        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low
        
        guesses += 1
        
        while True:
            feedback = input(f"Is {colors.BOLD}{guess}{colors.ENDC} too high (h), too low (l), or correct (c)? ").lower()
            if feedback in ['h', 'l', 'c']:
                break
            else:
                print(f"{colors.WARNING}Invalid input. Please enter 'h', 'l', or 'c'.{colors.ENDC}")

        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
            
    print(f"{colors.OKGREEN}Yay! I guessed your number, {guess}, correctly in {guesses} guesses!{colors.ENDC}")

def main():
    while True:
        clear_screen()
        print(f"{colors.HEADER}{colors.BOLD}Welcome to the Number Guessing Game!{colors.ENDC}")
        max_number = get_difficulty()
        play_game(max_number)
        
        while True:
            play_again = input("\nDo you want to play again (y/n)? ").lower()
            if play_again in ['y', 'n']:
                break
            else:
                print(f"{colors.WARNING}Invalid input. Please enter 'y' or 'n'.{colors.ENDC}")

        if play_again == 'n':
            print(f"{colors.OKBLUE}Thanks for playing!{colors.ENDC}")
            break

if __name__ == '__main__':
    main()
