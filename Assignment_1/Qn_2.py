# Function to perform all operations
def basic_operations(num1, num2):
    print("\n--- Results ---")
    print(f"Addition: {num1} + {num2} = {num1 + num2}")
    print(f"Multiplication: {num1} * {num2} = {num1 * num2}")
    
    # Check for division by zero
    if num2 != 0:
        print(f"Division: {num1} / {num2} = {num1 / num2}")
        print(f"Modulus (Remainder): {num1} % {num2} = {num1 % num2}")
    else:
        print("Division: Cannot divide by zero")
        print("Modulus (Remainder): Cannot divide by zero")
    
    print(f"Exponentiation: {num1} ** {num2} = {num1 ** num2}")


# Taking input from user
num1 = int(input("Enter the first integer: "))
num2 = int(input("Enter the second integer: "))

# Call the function
basic_operations(num1, num2)