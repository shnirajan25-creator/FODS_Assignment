# Function to determine the type of number
def number_type(num):
    if num > 0:
        if num % 2 == 0:
            print(f"{num} is Positive Even")
        else:
            print(f"{num} is Positive Odd")
    elif num < 0:
        if num % 2 == 0:
            print(f"{num} is Negative Even")
        else:
            print(f"{num} is Negative Odd")
    else:
        print("The number is 0 (Neither positive nor negative)")

# Take input from user
number = int(input("Enter a number: "))

# Call the function
number_type(number)