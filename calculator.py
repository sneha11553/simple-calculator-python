def calculator():
    """
    Main function that runs the calculator in a loop.
    Allows the user to perform multiple calculations until they choose to quit.
    """
    print("===== SIMPLE CALCULATOR =====")

    while True:
        try:
            
            num1 = float(input("Enter first number: "))

            
            num2 = float(input("Enter second number: "))

            
            operator = input("Enter operator (+, -, *, /): ").strip()

           
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                    continue  # Go back to the start of the loop
                result = num1 / num2
            else:
                # Handle invalid operators
                print("Error: Invalid operator. Please use +, -, *, or /.")
                continue  # Go back to the start of the loop

            
            print(f"Result: {num1} {operator} {num2} = {result}")

        except ValueError:
            # This catches cases where the user enters non-numeric values
            print("Error: Please enter valid numbers only.")
            continue  # Restart the calculation

        
        again = input("Do you want to perform another calculation? (yes/no): ").strip().lower()
        if again not in ('yes', 'y'):
            print("Thank you for using the Simple Calculator. Goodbye!")
            break



if __name__ == "__main__":
    calculator()
