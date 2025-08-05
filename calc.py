def calculator():
    """
    A simple calculator that performs addition, subtraction,
    multiplication, and division.
    """
    print("Welcome to the Simple Python Calculator!")

    try:
        num1 = float(input("Enter the first number: "))

        operator = input("Enter an operator (+, -, *, /): ")

        num2 = float(input("Enter the second number: "))

        result = 0 

        if operator == '+':
            result = num1 + num2
        elif operator == '-':
            result = num1 - num2
        elif operator == '*':
            result = num1 * num2
        elif operator == '/':
            # Check for division by zero
            if num2 == 0:
                print("Error: Cannot divide by zero!")
                return # Exit the function if division by zero occurs
            else:
                result = num1 / num2
        else:
            print("Invalid operator. Please use one of: +, -, *, /")
            return # Exit the function if an invalid operator is entered

        # Display the result
        print(f"The result of {num1} {operator} {num2} is: {result}")

    except ValueError:
        print("Invalid input. Please enter numbers only.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the calculator
calculator()