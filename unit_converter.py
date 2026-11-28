# unit_converter.py
# Project 4: Unit Converter
# Converts temperature, distance, weight and time.

from helpers import print_title, get_number, get_number_between


# ---------- the math ----------

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9

def celsius_to_kelvin(celsius):
    return celsius + 273.15

def kelvin_to_celsius(kelvin):
    return kelvin - 273.15

def km_to_miles(km):
    return km / 1.609344

def miles_to_km(miles):
    return miles * 1.609344

def meters_to_feet(meters):
    return meters / 0.3048

def feet_to_meters(feet):
    return feet * 0.3048

def kg_to_pounds(kg):
    return kg * 2.20462262

def pounds_to_kg(pounds):
    return pounds / 2.20462262

def grams_to_kg(grams):
    return grams / 1000

def kg_to_grams(kg):
    return kg * 1000

def hours_to_minutes(hours):
    return hours * 60

def minutes_to_hours(minutes):
    return minutes / 60

def minutes_to_seconds(minutes):
    return minutes * 60

def seconds_to_minutes(seconds):
    return seconds / 60


# ---------- small helper ----------

def show_answer(number, from_unit, answer, to_unit):
    # round() makes the answer short, like 98.6 instead of 98.60000000001
    print(str(number) + " " + from_unit + " = " + str(round(answer, 2)) + " " + to_unit)


# ---------- one menu for each kind of unit ----------

def convert_temperature():
    print("You chose temperature!")
    print("1. Celsius -> Fahrenheit")
    print("2. Fahrenheit -> Celsius")
    print("3. Celsius -> Kelvin")
    print("4. Kelvin -> Celsius")
    choice = get_number_between("Enter your choice: ", 1, 4)

    if choice == 1:
        celsius = get_number("Enter your temperature in Celsius: ")
        show_answer(celsius, "C", celsius_to_fahrenheit(celsius), "F")
    elif choice == 2:
        fahrenheit = get_number("Enter your temperature in Fahrenheit: ")
        show_answer(fahrenheit, "F", fahrenheit_to_celsius(fahrenheit), "C")
    elif choice == 3:
        celsius = get_number("Enter your temperature in Celsius: ")
        show_answer(celsius, "C", celsius_to_kelvin(celsius), "K")
    else:
        kelvin = get_number("Enter your temperature in Kelvin: ")
        if kelvin < 0:
            print("Error: Kelvin can not be less than 0.")
        else:
            show_answer(kelvin, "K", kelvin_to_celsius(kelvin), "C")


def convert_distance():
    print("You chose distance!")
    print("1. Kilometers -> Miles")
    print("2. Miles -> Kilometers")
    print("3. Meters -> Feet")
    print("4. Feet -> Meters")
    choice = get_number_between("Enter your choice: ", 1, 4)

    if choice == 1:
        km = get_number("Enter your distance in Kilometers: ")
        show_answer(km, "km", km_to_miles(km), "miles")
    elif choice == 2:
        miles = get_number("Enter your distance in Miles: ")
        show_answer(miles, "miles", miles_to_km(miles), "km")
    elif choice == 3:
        meters = get_number("Enter your distance in Meters: ")
        show_answer(meters, "m", meters_to_feet(meters), "ft")
    else:
        feet = get_number("Enter your distance in Feet: ")
        show_answer(feet, "ft", feet_to_meters(feet), "m")


def convert_weight():
    print("You chose weight!")
    print("1. Kilograms -> Pounds")
    print("2. Pounds -> Kilograms")
    print("3. Grams -> Kilograms")
    print("4. Kilograms -> Grams")
    choice = get_number_between("Enter your choice: ", 1, 4)

    if choice == 1:
        kg = get_number("Enter your weight in Kilograms: ")
        show_answer(kg, "kg", kg_to_pounds(kg), "lb")
    elif choice == 2:
        pounds = get_number("Enter your weight in Pounds: ")
        show_answer(pounds, "lb", pounds_to_kg(pounds), "kg")
    elif choice == 3:
        grams = get_number("Enter your weight in Grams: ")
        show_answer(grams, "g", grams_to_kg(grams), "kg")
    else:
        kg = get_number("Enter your weight in Kilograms: ")
        show_answer(kg, "kg", kg_to_grams(kg), "g")


def convert_time():
    print("You chose time!")
    print("1. Hours -> Minutes")
    print("2. Minutes -> Hours")
    print("3. Minutes -> Seconds")
    print("4. Seconds -> Minutes")
    choice = get_number_between("Enter your choice: ", 1, 4)

    if choice == 1:
        hours = get_number("Enter your time in Hours: ")
        show_answer(hours, "hours", hours_to_minutes(hours), "minutes")
    elif choice == 2:
        minutes = get_number("Enter your time in Minutes: ")
        show_answer(minutes, "minutes", minutes_to_hours(minutes), "hours")
    elif choice == 3:
        minutes = get_number("Enter your time in Minutes: ")
        show_answer(minutes, "minutes", minutes_to_seconds(minutes), "seconds")
    else:
        seconds = get_number("Enter your time in Seconds: ")
        show_answer(seconds, "seconds", seconds_to_minutes(seconds), "minutes")


def run_unit_converter():
    while True:
        print_title("Unit Converter")
        print("1. Temperature")
        print("2. Distance")
        print("3. Weight")
        print("4. Time")
        print("0. Back to main menu")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            convert_temperature()
        elif choice == "2":
            convert_distance()
        elif choice == "3":
            convert_weight()
        elif choice == "4":
            convert_time()
        elif choice == "0":
            print("Leaving the Unit Converter.")
            break
        else:
            print("Invalid choice! Please enter a number from the menu.")


# This part only runs if you start this file by itself:
#   python3 unit_converter.py
if __name__ == "__main__":
    run_unit_converter()
