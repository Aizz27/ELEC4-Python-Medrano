def divide_numbers():
    try:
        a = float(input("First number: "))
        b = float(input("Second number: "))
        result = a / b
    except ValueError:
        print("Error: please type numbers only.")
    except ZeroDivisionError:
        print("Error: you cannot divide by zero.")
    else:
        print(f"Result: {result}")
    finally:
        print("(Division finished)")


def get_item():
    items = ["Pen", "Notebook", "Ruler", "Eraser"]
    try:
        position = int(input("Enter item number (1-4): "))
        print("Item:", items[position - 1])
    except ValueError:
        print("Error: item number must be a whole number.")
    except IndexError:
        print("Error: there is no item with that number.")


def read_age():
    try:
        age = int(input("Enter your age: "))
        if age < 0 or age > 120:
            raise ValueError("Age must be between 0 and 120.")
        print(f"Your age is {age}.")
    except ValueError as error:
        print("Error:", error)


def open_file():
    name = input("File name to open: ")
    try:
        with open(name, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("Error: that file does not exist.")


def main():
    while True:
        print("\n=== Safe Menu Program ===")
        print("1. Divide two numbers")
        print("2. Get an item from a list")
        print("3. Enter your age")
        print("4. Open a file")
        print("5. Exit")
        choice = input("Choose (1-5): ")

        if choice == "1":
            divide_numbers()
        elif choice == "2":
            get_item()
        elif choice == "3":
            read_age()
        elif choice == "4":
            open_file()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1 to 5.")


main()
