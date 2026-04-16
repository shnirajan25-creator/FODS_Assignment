import math

# Function to perform all calculations
def number_operations(num):
    print("\n--- Calculations ---")
    
    # I. Cube
    cube = num ** 3
    print(f"Cube of {num} = {cube:.2f}")
    
    # II. Cube root (handles negative numbers correctly)
    cube_root = math.copysign(abs(num) ** (1/3), num)
    print(f"Cube root of {num} = {cube_root:.2f}")
    
    # III. Natural logarithm (ln)
    if num > 0:
        ln = math.log(num)
        print(f"Natural logarithm (ln) of {num} = {ln:.2f}")
    else:
        print(f"Natural logarithm (ln) of {num} is undefined (must be > 0)")
    
    # IV. Base-2 logarithm
    if num > 0:
        log2 = math.log2(num)
        print(f"Base-2 logarithm of {num} = {log2:.2f}")
    else:
        print(f"Base-2 logarithm of {num} is undefined (must be > 0)")
    
    # V. Number raised to the power of 6
    power6 = num ** 6
    print(f"{num} raised to the power of 6 = {power6:.2f}")


# Take input from user safely
try:
    num = float(input("Enter a number: "))
    number_operations(num)
except ValueError:
    print("Invalid input! Please enter a valid number.")