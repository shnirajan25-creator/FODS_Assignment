def check_armstrong(num_str):
    # Convert string to integer
    num = int(num_str)
    
    # Find number of digits
    power = len(num_str)
    
    # Calculate sum of digits raised to power
    total = 0
    for digit in num_str:
        total += int(digit) ** power
    
    # Check Armstrong condition
    if total == num:
        return True
    else:
        return False


# Taking input from user
number = input("Enter a number: ")

# Function call and output
result = check_armstrong(number)

print("\n----- Result -----")
if result:
    print(f"{number} is an Armstrong number.")
else:
    print(f"{number} is NOT an Armstrong number.")