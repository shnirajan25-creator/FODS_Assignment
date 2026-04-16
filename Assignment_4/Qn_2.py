# Take input from user
numbers = []

print("Enter at least 12 numbers:")

for i in range(12):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)

# Sort the list
numbers.sort()

# Display sorted list
print("\nSorted List:", numbers)

# Perform slicing operations
slice1 = numbers[3:6]
slice2 = numbers[6:9]
slice3 = numbers[4:10]

# Display sliced results
print("Elements from index 3 to 6:", slice1)
print("Elements from index 6 to 9:", slice2)
print("Elements from index 4 to 10:", slice3)