positive_sum = 0
negative_sum = 0

while True:
    print("\n    MENU    ")
    print("1. Enter a number")
    print("2. Show sums")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        num = float(input("Enter a number: "))

        if num > 0:
            positive_sum += num
        elif num < 0:
            negative_sum += num
        else:
            print("Zero is neither positive nor negative.")

    elif choice == '2':
        print("\nSum of positive numbers:", positive_sum)
        print("Sum of negative numbers:", negative_sum)

    elif choice == '3':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please try again.") 