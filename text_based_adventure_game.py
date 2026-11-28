# text_based_adventure_game.py
# Project 6: Text-based Adventure Game - Escape the Haunted House!
# The player picks doors and paths. Some choices win, some lose.
#
# Every room is its own function.
# Each room function returns "win" or "lose" so we know how the game ended.

from helpers import print_title, get_number_between


def ask_choice(options):
    # Print the numbered options and return the number the player picks.
    # Example: ask_choice(["Run away", "Hide"]) -> 1 or 2
    print()
    number = 1
    for option in options:
        print(str(number) + ". " + option)
        number = number + 1
    return get_number_between("Enter your choice: ", 1, len(options))


def game_over():
    print("YOU DIED! GAME OVER!")
    return "lose"


def you_won(message):
    print(message)
    return "win"


# ---------- LEFT DOOR: the library ----------

def footsteps_path():
    print("\nYou followed the footsteps.")
    print("A ghost suddenly appeared!")
    choice = ask_choice(["Run away", "Hide behind a statue"])

    if choice == 1:
        print("You tried to run away!")
        print("But the ghost caught you!")
        return game_over()
    else:
        print("You hid behind the statue.")
        print("The ghost passed without noticing you.")
        print("You discovered a hidden staircase!")
        print("You followed it and escaped!")
        return you_won("CONGRATULATIONS! YOU WON!")


def riddle_door():
    print("\nYou entered the dark tunnel.")
    print("You discovered another locked door!")
    print("There is a strange message on the door.")
    print("It says: Solve the riddle to escape!")
    print("\nWhat has keys but cannot open locks?")
    answer = ask_choice(["A piano", "A clock", "A mirror"])

    if answer == 1:
        print("Correct answer!")
        print("The door opened!")
        print("You found the exit!")
        return you_won("CONGRATULATIONS! YOU WON!")
    else:
        print("Wrong answer!")
        print("The door disappeared!")
        print("You are trapped forever!")
        print("GAME OVER!")
        return "lose"


def secret_passage():
    print("\nYou opened the door!")
    print("You discovered a secret passage.")
    print("There are two paths ahead.")
    choice = ask_choice(["Follow the strange footsteps", "Enter the dark tunnel"])

    if choice == 1:
        return footsteps_path()
    else:
        return riddle_door()


def bookshelves():
    print("\nYou searched the bookshelves.")
    print("You discovered a mysterious note!")
    print("The note says: 'The darkness hides the truth.'")
    print("You hear footsteps approaching!")
    choice = ask_choice(["Hide under the table", "Run toward the door"])

    if choice == 1:
        print("You hid under the table.")
        print("The footsteps disappeared.")
        print("You found a secret trapdoor!")
        print("You climbed through it and escaped!")
        return you_won("CONGRATULATIONS! YOU WON!")
    else:
        print("You ran toward the door.")
        print("But a ghost was waiting for you!")
        return game_over()


def library():
    print("\nYou entered the mysterious library.")
    print("You found a hidden key under an old book!")
    print("There is a locked door in front of you.")
    choice = ask_choice(["Use the key to open the door", "Search the bookshelves"])

    if choice == 1:
        return secret_passage()
    else:
        return bookshelves()


# ---------- RIGHT DOOR: the basement ----------

def hidden_tunnel():
    print("\nYou picked up the flashlight.")
    print("You discovered a hidden tunnel!")
    print("You entered the tunnel.")
    print("There is a window and another door.")
    choice = ask_choice(["Open the window", "Open the mysterious door"])

    if choice == 1:
        print("You opened the window.")
        print("You climbed outside!")
        return you_won("CONGRATULATIONS! YOU ESCAPED!")
    else:
        print("You opened the mysterious door.")
        print("A friendly ghost appeared!")
        print("The ghost showed you a secret exit.")
        return you_won("SECRET ENDING! YOU WON!")


def behind_boxes():
    print("\nYou hid behind some boxes.")
    print("The ghost passed without seeing you.")
    print("You noticed a flashlight and an old chest.")
    choice = ask_choice(["Pick up the flashlight", "Open the old chest"])

    if choice == 1:
        return hidden_tunnel()
    else:
        print("\nYou opened the old chest.")
        print("A loud alarm started ringing!")
        print("The ghost heard the noise.")
        print("The ghost caught you!")
        return game_over()


def basement():
    print("\nYou entered the dark basement.")
    print("You encountered a ghost!!!!!")
    print("The ghost started chasing you!")
    choice = ask_choice(["Hide behind some boxes", "Run toward the staircase"])

    if choice == 1:
        return behind_boxes()
    else:
        print("\nYou ran toward the staircase.")
        print("Suddenly, the stairs collapsed!")
        print("You fell into a dark hole!")
        return game_over()


# ---------- the start of the game ----------

def get_player_name():
    # The name can only have letters and spaces
    while True:
        name = input("Enter your name: ").strip()
        if name == "" or not name.replace(" ", "").isalpha():
            print("Invalid! Please enter a valid name")
        else:
            return name.title()


def play_one_game(name):
    print("\nYou woke up in a dark hallway, " + name + ".")
    print("There are two doors in front of you.")
    door = ask_choice(["Enter the left door which leads to the library.",
                       "Enter the right door which leads to the basement."])

    if door == 1:
        return library()
    else:
        return basement()


def run_adventure_game():
    # Count wins and losses while the program is open
    wins = 0
    losses = 0

    while True:
        print_title("Escape the Haunted House!!!")
        print("1. Start Game")
        print("0. Back to main menu")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = get_player_name()
            print("Welcome,", name)

            # Keep playing until the player says no
            while True:
                result = play_one_game(name)
                if result == "win":
                    wins = wins + 1
                else:
                    losses = losses + 1
                print("\nWins:", wins, " Losses:", losses)

                print("\nWould you like to play again?")
                again = ask_choice(["Yes", "No"])
                if again == 2:
                    print("Thanks for playing, " + name + "!")
                    break

        elif choice == "0":
            print("Leaving the Haunted House.")
            break
        else:
            print("Invalid choice!")


# This part only runs if you start this file by itself:
#   python3 text_based_adventure_game.py
if __name__ == "__main__":
    run_adventure_game()
