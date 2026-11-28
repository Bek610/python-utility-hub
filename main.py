# main.py
# Python Utility Hub - START THE PROGRAM HERE
# How to run:  python3 main.py
#
# This file shows the main menu and opens one of the six projects:
#   1. Simple Calculator        (Bilguun)
#   2. To-Do List               (Bilguun)
#   3. Number Guessing Game     (Bilguun)
#   4. Unit Converter           (Tsogzolmaa)
#   5. Password Generator       (Tsogzolmaa)
#   6. Text Adventure Game      (Tsogzolmaa)

from calculator import Calculator
from todo_list import TodoList
from guessing_game import GuessingGame
from unit_converter import run_unit_converter
from password_generator import run_password_generator
from text_based_adventure_game import run_adventure_game
from helpers import print_title, ask_yes_no


def show_main_menu():
    print_title("Main Menu")
    print("1. Simple Calculator")
    print("2. To-Do List")
    print("3. Number Guessing Game")
    print("4. Unit Converter")
    print("5. Password Generator")
    print("6. Escape the Haunted House (Adventure Game)")
    print("0. Exit")


def main():
    print_title("Welcome to the Python Utility Hub")

    # Make one object for each of the class-based programs.
    # (So the calculator history is kept while the program is open.)
    calculator = Calculator()
    todo = TodoList()
    game = GuessingGame()

    while True:
        show_main_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            calculator.run()
        elif choice == "2":
            todo.run()
        elif choice == "3":
            game.run()
        elif choice == "4":
            run_unit_converter()
        elif choice == "5":
            run_password_generator()
        elif choice == "6":
            run_adventure_game()
        elif choice == "0":
            if ask_yes_no("Do you really want to exit?"):
                print("Goodbye! Thank you for using the Utility Hub.")
                break
        else:
            print("Error: '" + choice + "' is not on the menu.")


# The program starts here
try:
    main()
except KeyboardInterrupt:
    # The user pressed Ctrl+C
    print()
    print("Program closed. Goodbye!")
