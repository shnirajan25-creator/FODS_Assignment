import datetime

# Function to perform operations
def perform_operations(numbers):
    # Initialize results
    addition = sum(numbers)
    subtraction = numbers[0]
    multiplication = 1
    division = numbers[0]
    
    for i in range(1, len(numbers)):
        subtraction -= numbers[i]
        multiplication *= numbers[i]
        # Handle division by zero
        if numbers[i] != 0:
            division /= numbers[i]
        else:
            division = "Undefined (division by zero)"
    
    return addition, subtraction, multiplication, division

# Create a file with current date and time
timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"results_{timestamp}.txt"

while True:
    # Accept input from user
    user_input = input("\nEnter a list of integers separated by space (or type 'exit' to quit): ")
    if user_input.lower() == 'exit':
        break
    
    # Convert input to a list of integers
    try:
        numbers = list(map(int, user_input.split()))
        if len(numbers) == 0:
            print("No numbers entered. Please try again.")
            continue
    except ValueError:
        print("Invalid input! Please enter integers only.")
        continue
    
    # Perform operations
    add, sub, mul, div = perform_operations(numbers)
    
    # Save results to file
    with open(filename, "a") as file:
        file.write(f"Numbers: {numbers}\n")
        file.write(f"Addition: {add}\n")
        file.write(f"Subtraction: {sub}\n")
        file.write(f"Multiplication: {mul}\n")
        file.write(f"Division: {div}\n")
        file.write("-" * 40 + "\n")
    
    print(f"Results saved to {filename}")

# Display the contents of the file in a neatly formatted way
print("\n===== Contents of the Results File =====\n")
try:
    with open(filename, "r") as file:
        print(file.read())
except FileNotFoundError:
    print(f"No results file found ({filename}).")