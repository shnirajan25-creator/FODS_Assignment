# Input range from user
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

prime_count = 0
prime_sum = 0

print("Prime numbers are:")

for num in range(start, end + 1):
    if num > 1:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num)
            prime_count += 1
            prime_sum += num

# Display results
print("\nTotal prime numbers:", prime_count)
print("Sum of prime numbers:", prime_sum)