import numpy as np   # Import NumPy library

# Create a NumPy array
arr = np.array([10, 20, 30, 40, 50])

# Display the original array
print("Original Array:", arr)

# a) Find the total sum of elements
total_sum = np.sum(arr)
print("Total Sum of elements:", total_sum)

# b) Calculate the mean value of the array
mean_value = np.mean(arr)
print("Mean value of array:", mean_value)

# c) Identify the largest and smallest values
max_value = np.max(arr)
min_value = np.min(arr)

print("Largest value in array:", max_value)
print("Smallest value in array:", min_value)