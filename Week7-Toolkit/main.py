# main.py
# Menu program that uses the functions from helpers.py

from helpers import (
    celsius_to_fahrenheit,
    count_words,
    generate_password,
    calculate_tip,
)


def show_menu():
    """Print the menu."""
    print("\n===== Toolkit =====")
    print("1. Celsius to Fahrenheit")
    print("2. Word counter")
    print("3. Password generator")
    print("4. Tip calculator")
    print("5. Exit")


def main():
    """Run the menu loop."""
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            try:
                c = float(input("Celsius: "))
                print(f"{c} C = {celsius_to_fahrenheit(c):.1f} F")
            except ValueError:
                print("Please enter a number.")
        elif choice == "2":
            text = input("Enter text: ")
            print(f"Words: {count_words(text)}")
        elif choice == "3":
            try:
                length = int(input("Password length: "))
                print(f"Password: {generate_password(length)}")
            except ValueError:
                print("Please enter a whole number.")
        elif choice == "4":
            try:
                bill = float(input("Bill amount: "))
                percent = float(input("Tip percent: "))
                print(f"Tip: {calculate_tip(bill, percent):.2f}")
            except ValueError:
                print("Please enter numbers.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()