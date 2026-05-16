def addition(a, b):
    return a + b


def subtraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    return a / b

while True:
    try:
        choice = input(
            "Enter operation (add, subtraction, multiplication, division): "
        ).lower()

        value_1 = float(input("Enter first number: "))
        value_2 = float(input("Enter second number: "))

        if choice in ['add', 'addition']:
            result = addition(value_1, value_2)
            print(f"Addition: {value_1} + {value_2} = {result}")

        elif choice in ['sub', 'subtraction']:
            result = subtraction(value_1, value_2)
            print(f"Subtraction: {value_1} - {value_2} = {result}")

        elif choice in ['mul', 'multiplication']:
            result = multiplication(value_1, value_2)
            print(f"Multiplication: {value_1} * {value_2} = {result}")

        elif choice in ['div', 'division']:
            result = division(value_1, value_2)
            print(f"Division: {value_1} / {value_2} = {result}")

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter numbers only!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except Exception as e:
        print("An error occurred:", e)

    again = str(input("\nDo you want another calculation? (yes/no):"))
    if again =="no".lower():
        print("CalCulator Closed")
        break