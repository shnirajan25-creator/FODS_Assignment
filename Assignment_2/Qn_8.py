# Function to remove duplicates and sort
def remove_duplicates_and_sort(numbers_list):
    """
    Accepts a list of numbers.
    Returns a new list with duplicates removed and sorted in ascending order.
    """
    # Remove duplicates using set, then convert back to list
    unique_numbers = list(set(numbers_list))
    # Sort in ascending order
    unique_numbers.sort()
    return unique_numbers


# Accepting input from user
user_input = input("Enter numbers separated by spaces: ")
# Convert input string to a list of integers
numbers = list(map(int, user_input.split()))

# Call the function
result = remove_duplicates_and_sort(numbers)

# Display the output
print("\nOriginal List:", numbers)
print("List after removing duplicates and sorting:", result)