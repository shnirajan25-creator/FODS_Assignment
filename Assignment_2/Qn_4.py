def count_frequency(numbers):
    freq_dict = {}
    
    for num in numbers:
        if num in freq_dict:
            freq_dict[num] += 1
        else:
            freq_dict[num] = 1
            
    return freq_dict


# Test cases
list1 = [1, 2, 2, 3, 1, 4]
list2 = [5, 5, 5, 5]
list3 = [7, 8, 7, 9, 8, 7]

# Function calls and output
print("List 1:", list1)
print("Frequency:", count_frequency(list1))

print("\nList 2:", list2)
print("Frequency:", count_frequency(list2))

print("\nList 3:", list3)
print("Frequency:", count_frequency(list3))