def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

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