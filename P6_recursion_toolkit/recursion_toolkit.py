def factorial(n):
    """n! = n x (n-1) x ... x 1"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    """Return the nth Fibonacci number (0, 1, 1, 2, 3, 5, ...)."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def sum_digits(n):
    """Add all the digits of a number."""
    if n < 10:
        return n
    return (n % 10) + sum_digits(n // 10)

def reverse_string(text):
    if len(text) <= 1:
        return text
    return reverse_string(text[1:]) + text[0]


def is_palindrome(text):
    text = text.lower().replace(" ", "")
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])


def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)


def ask_number(label):
    while True:
        value = input(label)
        if value.isdigit():
            return int(value)
        print("Please type a whole number (0 or higher).")


def main():
    while True:
        print("\n=== Recursion Toolkit ===")
        print("1. Factorial")
        print("2. Fibonacci")
        print("3. Sum of digits")
        print("4. Reverse a string")
        print("5. Palindrome checker")
        print("6. Power")
        print("7. Exit")
        choice = input("Choose (1-7): ")

        if choice == "1":
            n = ask_number("Enter a number (0-20): ")
            if n > 20:
                print("Please use 20 or lower.")
            else:
                print(f"{n}! = {factorial(n)}")
        elif choice == "2":
            n = ask_number("Enter position (0-30): ")
            if n > 30:
                print("Please use 30 or lower.")
            else:
                print(f"Fibonacci({n}) = {fibonacci(n)}")
        elif choice == "3":
            n = ask_number("Enter a number: ")
            print(f"Sum of digits = {sum_digits(n)}")
        elif choice == "4":
            text = input("Enter a word or sentence: ")
            print("Reversed:", reverse_string(text))
        elif choice == "5":
            text = input("Enter a word or sentence: ")
            if is_palindrome(text):
                print("Yes, it is a palindrome.")
            else:
                print("No, it is not a palindrome.")
        elif choice == "6":
            base = ask_number("Base: ")
            exponent = ask_number("Exponent: ")
            print(f"{base} ^ {exponent} = {power(base, exponent)}")
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 to 7.")


main()
