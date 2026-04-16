def reverse_sort_names(names_list):
    """
    Accepts a list of student names and returns it sorted in reverse alphabetical order.
    """
    # Sort the list in reverse alphabetical order (case-insensitive)
    sorted_list = sorted(names_list, reverse=True, key=str.lower)
    return sorted_list


# Test cases
students1 = ["Nirajan", "satya", "ujwal", "pranshu"]
students2 = ["surya", "prassna", "binit", "nitesh"]
students3 = ["suresh", "Bikash", "biswash", "prience"]

# Function calls and output
print("Original List 1:", students1)
print("Reverse Sorted:", reverse_sort_names(students1))

print("\nOriginal List 2:", students2)
print("Reverse Sorted:", reverse_sort_names(students2))

print("\nOriginal List 3:", students3)
print("Reverse Sorted:", reverse_sort_names(students3))