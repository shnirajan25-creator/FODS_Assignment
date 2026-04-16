# Take input from user
user_input = input("Enter a positive integer: ")

# Check if input is a valid positive integer
if user_input.isdigit():
    number = int(user_input)

    if number < 0:
        print("Invalid input! Please enter a positive integer.")
    else:
        factorial = 1

        for i in range(1, number + 1):
            factorial *= i

        print("Factorial of", number, "is:", factorial)

else:
    print("Invalid input! Please enter a positive integer.")