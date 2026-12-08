def get_positive_integer():
    """Prompt until the user enters a valid positive integer."""
    while True:
        try:
            value = int(input("Enter a positive integer: "))
            if value > 0:
                return value
            print("Please enter a positive integer greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a valid integer.")


def main():
    num = get_positive_integer()

    # Demonstrating pass in a placeholder check for large numbers
    if num > 1000:
        pass  # Placeholder: factorial output may be very large

    while True:
        print("\n========== NUMBER ANALYSIS ==========")
        print(f"Current Number: {num}")
        print("1. Check Prime Number")
        print("2. Check Palindrome")
        print("3. Check Armstrong Number")
        print("4. Find Factorial")
        print("5. Sum of Digits")
        print("6. Reverse Number")
        print("7. Change Number")
        print("8. Exit")

        try:
            choice = int(input("Enter your choice (1-8): "))
        except ValueError:
            print("Invalid input! Please enter a number between 1 and 8.")
            continue

        # 1. Prime Number (demonstrating for...else and break)
        if choice == 1:
            if num == 1:
                print(f"{num} is not a prime number.")
            else:
                for i in range(2, int(num ** 0.5) + 1):
                    if num % i == 0:
                        print(f"{num} is not a prime number.")
                        break
                else:
                    print(f"{num} is a prime number.")

        # 2. Palindrome
        elif choice == 2:
            temp = num
            reverse = 0
            while temp > 0:
                digit = temp % 10
                reverse = reverse * 10 + digit
                temp //= 10

            if num == reverse:
                print(f"{num} is a palindrome.")
            else:
                print(f"{num} is not a palindrome.")

        # 3. Armstrong Number
        elif choice == 3:
            temp = num
            digits = 0
            while temp > 0:
                digits += 1
                temp //= 10

            temp = num
            total = 0
            while temp > 0:
                digit = temp % 10
                total += digit ** digits
                temp //= 10

            if total == num:
                print(f"{num} is an Armstrong number.")
            else:
                print(f"{num} is not an Armstrong number.")

        # 4. Factorial
        elif choice == 4:
            factorial = 1
            for i in range(1, num + 1):
                factorial *= i
            print(f"Factorial of {num} = {factorial}")

        # 5. Sum of Digits
        elif choice == 5:
            temp = num
            digit_sum = 0
            while temp > 0:
                digit_sum += temp % 10
                temp //= 10
            print(f"Sum of digits of {num} = {digit_sum}")

        # 6. Reverse Number
        elif choice == 6:
            temp = num
            reverse = 0
            while temp > 0:
                digit = temp % 10
                reverse = reverse * 10 + digit
                temp //= 10
            print(f"Reverse of {num} = {reverse}")

        # 7. Change Number
        elif choice == 7:
            num = get_positive_integer()
            continue

        # 8. Exit
        elif choice == 8:
            print("Exiting program...")
            break

        else:
            print("Invalid choice! Please select 1-8.")
            continue


if __name__ == "__main__":
    main()
