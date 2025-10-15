def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero!"
    return a / b

def main():
    print("=== Simple Calculator ===")
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    print("Choose operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    choice = input("Your choice: ")

    if choice == "1":
        print(f"Result: {add(a, b)}")
    elif choice == "2":
        print(f"Result: {subtract(a, b)}")
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()
    print("3. Multiplication (*)")
    print("4. Division (/)")
    choice = input("Your choice: ")

    if choice == "1":
        print(f"Result: {add(a, b)}")
    elif choice == "2":
        print(f"Result: {subtract(a, b)}")
    elif choice == "3":
        print(f"Result: {multiply(a, b)}")
    elif choice == "4":
        print(f"Result: {divide(a, b)}")
    else:
        print("Invalid choice!")