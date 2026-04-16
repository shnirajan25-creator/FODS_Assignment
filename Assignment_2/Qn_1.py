def calculate(num1, num2):
    sum_val = num1 + num2
    diff_val = num1 - num2
    product_val = num1 * num2

    if num2 != 0:
        quotient_val = num1 / num2
    else:
        quotient_val = "Undefined (division by zero)"

    print("Sum:", sum_val)
    print("Difference:", diff_val)
    print("Product:", product_val)
    print("Quotient:", quotient_val)


# Taking input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

calculate(a, b)