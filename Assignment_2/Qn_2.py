# Function for Addition
def add(a, b):
    return a + b

# Function for Multiplication
def multiply(a, b):
    return a * b

# Function for Division
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Undefined (division by zero)"

# Function for Floor Division
def floor_divide(a, b):
    if b != 0:
        return a // b
    else:
        return "Undefined (division by zero)"

# Function for Exponentiation
def exponent(a, b):
    return a ** b

# Take input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Display results with proper formatting
print("\nResults of Mathematical Operations:")
print(f"1. Addition: {num1} + {num2} = {add(num1, num2)}")
print(f"2. Multiplication: {num1} * {num2} = {multiply(num1, num2)}")
print(f"3. Division: {num1} / {num2} = {divide(num1, num2)}")
print(f"4. Floor Division: {num1} // {num2} = {floor_divide(num1, num2)}")
print(f"5. Exponentiation: {num1} ** {num2} = {exponent(num1, num2)}")