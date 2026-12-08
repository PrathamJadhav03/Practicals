from datetime import datetime
import math
import random

from utility.data_analysis import (
    generate_sample_data,
    mean,
    median,
    mode,
    standard_deviation,
    variance,
)
from utility.math_ops import (
    add,
    divide,
    factorial,
    is_prime,
    modulus,
    multiply,
    power,
    square_root,
    subtract,
)
from utility.string_ops import (
    capitalize_string,
    count_consonants,
    count_vowels,
    is_anagram,
    is_palindrome,
    remove_whitespace,
    reverse_string,
    to_lowercase,
    to_uppercase,
)


def math_menu():
    while True:
        print("\n--- Mathematical Operations ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Modulus")
        print("7. Factorial")
        print("8. Check Prime")
        print("9. Square Root")
        print("10. Back to Main Menu")
        choice = input("Choose an operation (1-10): ").strip()

        try:
            if choice == "1":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"Result: {add(a, b)}")
            elif choice == "2":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"Result: {subtract(a, b)}")
            elif choice == "3":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"Result: {multiply(a, b)}")
            elif choice == "4":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"Result: {divide(a, b)}")
            elif choice == "5":
                a = float(input("Enter base number: "))
                b = float(input("Enter exponent: "))
                print(f"Result: {power(a, b)}")
            elif choice == "6":
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print(f"Result: {modulus(a, b)}")
            elif choice == "7":
                n = int(input("Enter a non-negative integer: "))
                print(f"Result: {factorial(n)}")
            elif choice == "8":
                n = int(input("Enter an integer: "))
                print(f"Is {n} prime? {'Yes' if is_prime(n) else 'No'}")
            elif choice == "9":
                n = float(input("Enter a non-negative number: "))
                print(f"Square Root: {square_root(n):.4f} (math.pi ref: {math.pi:.4f})")
            elif choice == "10":
                break
            else:
                print("Invalid choice. Please select 1-10.")
        except ValueError as e:
            print(f"Error: {e}")


def string_menu():
    while True:
        print("\n--- String Operations ---")
        print("1. Reverse String")
        print("2. Check Palindrome")
        print("3. Count Vowels")
        print("4. Count Consonants")
        print("5. Convert to Uppercase")
        print("6. Convert to Lowercase")
        print("7. Capitalize String")
        print("8. Remove Whitespace")
        print("9. Check Anagram")
        print("10. Back to Main Menu")
        choice = input("Choose an operation (1-10): ").strip()

        if choice == "1":
            s = input("Enter a string: ")
            print(f"Reversed String: {reverse_string(s)}")
        elif choice == "2":
            s = input("Enter a string: ")
            print(f"Is Palindrome? {'Yes' if is_palindrome(s) else 'No'}")
        elif choice == "3":
            s = input("Enter a string: ")
            print(f"Vowel Count: {count_vowels(s)}")
        elif choice == "4":
            s = input("Enter a string: ")
            print(f"Consonant Count: {count_consonants(s)}")
        elif choice == "5":
            s = input("Enter a string: ")
            print(f"Uppercase String: {to_uppercase(s)}")
        elif choice == "6":
            s = input("Enter a string: ")
            print(f"Lowercase String: {to_lowercase(s)}")
        elif choice == "7":
            s = input("Enter a string: ")
            print(f"Capitalized String: {capitalize_string(s)}")
        elif choice == "8":
            s = input("Enter a string: ")
            print(f"String without Whitespace: {remove_whitespace(s)}")
        elif choice == "9":
            s1 = input("Enter first string: ")
            s2 = input("Enter second string: ")
            print(f"Are Anagrams? {'Yes' if is_anagram(s1, s2) else 'No'}")
        elif choice == "10":
            break
        else:
            print("Invalid choice. Please select 1-10.")


def data_menu():
    print("\n--- Data Analysis ---")
    numbers = input(
        "Enter numbers separated by spaces (or press Enter for random sample): "
    ).strip()
    try:
        if numbers:
            data = list(map(float, numbers.split()))
        else:
            data = generate_sample_data(size=8, low=10, high=99)
            print(f"Generated Random Sample: {data}")

        print(f"Mean              : {mean(data):.2f}")
        print(f"Median            : {median(data):.2f}")
        print(f"Mode              : {mode(data)}")
        print(f"Variance          : {variance(data):.2f}")
        print(f"Standard Deviation: {standard_deviation(data):.2f}")
    except ValueError as e:
        print(f"Data Error: {e}")


def display_current_datetime():
    now = datetime.now()
    lucky_number = random.randint(1, 100)
    print(f"Current Date and Time: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Random Number of the Moment: {lucky_number}")


def main():
    while True:
        print("\n--- Main Menu ---")
        print("1. Mathematical Operations")
        print("2. String Operations")
        print("3. Data Analysis")
        print("4. Display Current Date and Time")
        print("5. Exit")
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            math_menu()
        elif choice == "2":
            string_menu()
        elif choice == "3":
            data_menu()
        elif choice == "4":
            display_current_datetime()
        elif choice == "5":
            print("Exiting the program.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
