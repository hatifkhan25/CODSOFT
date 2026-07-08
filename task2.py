#calculator program

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Division by zero is not possible."
    return a / b


while True:
    print("\n-- SIMPLE CALCULATOR --")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using the calculator!")
        break

    if choice in ("1", "2", "3", "4"):
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        if choice == "1":
            result = add(num1, num2)
            print("Addition =", result)

        elif choice == "2":
            result = subtract(num1, num2)
            print("Subtraction =", result)

        elif choice == "3":
            result = multiply(num1, num2)
            print("Multiplication =", result)

        elif choice == "4":
            result = divide(num1, num2)
            print("Division =", result)

    else:
        print("Invalid choice! Please enter a valid choice.")