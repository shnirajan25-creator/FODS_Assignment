# User input for range
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

count = 0
total_sum = 0

print("\nNumbers divisible by 9 but NOT by 6:\n")

for num in range(start, end + 1):
    if num % 9 == 0 and num % 6 != 0:
        print(num, end=" ")
        count += 1
        total_sum += num

# Final results
print("\n\nTotal numbers:", count)
print("Sum of numbers:", total_sum)