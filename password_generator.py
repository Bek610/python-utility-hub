# password_generator.py
# Project 5: Password Generator
# The user chooses a length and what kind of characters to use,
# and the program makes a random password.

import random
import string
from helpers import print_title, get_whole_number, ask_yes_no


def make_password(length, use_letters, use_digits, use_symbols):
    # Put together all the characters we are allowed to use
    characters = ""
    if use_letters:
        characters = characters + string.ascii_letters
    if use_digits:
        characters = characters + string.digits
    if use_symbols:
        characters = characters + string.punctuation

    # Pick a random character "length" times
    password = ""
    for i in range(length):
        password = password + random.choice(characters)
    return password


def password_strength(password):
    # Give the password a score from 0 to 4
    score = 0
    if len(password) >= 12:
        score = score + 1

    has_letter = False
    has_digit = False
    has_symbol = False
    for character in password:
        if character.isalpha():
            has_letter = True
        elif character.isdigit():
            has_digit = True
        else:
            has_symbol = True

    if has_letter:
        score = score + 1
    if has_digit:
        score = score + 1
    if has_symbol:
        score = score + 1

    if score <= 2:
        return "Weak"
    elif score == 3:
        return "Medium"
    else:
        return "Strong"


def get_length():
    # Ask for the length. A safe password needs at least 8 characters.
    while True:
        length = get_whole_number("Enter your password length (8-64): ")
        if length < 8:
            print("A safe password's length must be at least 8.")
        elif length > 64:
            print("That is too long. Please choose 64 or less.")
        else:
            return length


def generate_password():
    length = get_length()

    # The user must choose at least one kind of character
    while True:
        use_letters = ask_yes_no("Use letters?")
        use_digits = ask_yes_no("Use numbers?")
        use_symbols = ask_yes_no("Use symbols (like ! @ #)?")
        if use_letters or use_digits or use_symbols:
            break
        print("Error: you must choose at least one kind of character.")

    password = make_password(length, use_letters, use_digits, use_symbols)
    print("Generated Password:", password)
    print("Strength:", password_strength(password))
    return password


def show_saved(saved_passwords):
    # Show the passwords made while the program is open
    if len(saved_passwords) == 0:
        print("No passwords made yet.")
        return
    print("Passwords made in this session:")
    number = 1
    for password in saved_passwords:
        print(str(number) + ". " + password)
        number = number + 1


def run_password_generator():
    # A list that keeps every password made while the program is open
    saved_passwords = []

    while True:
        print_title("Password Generator")
        print("1. Generate a Password")
        print("2. Show my passwords")
        print("0. Back to main menu")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            password = generate_password()
            saved_passwords.append(password)
        elif choice == "2":
            show_saved(saved_passwords)
        elif choice == "0":
            print("Leaving the Password Generator.")
            break
        else:
            print("Invalid choice")


# This part only runs if you start this file by itself:
#   python3 password_generator.py
if __name__ == "__main__":
    run_password_generator()
