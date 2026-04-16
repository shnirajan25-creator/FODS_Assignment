import numpy as np   # Import NumPy library

# Generate random integers (1D array of size 12)
arr = np.random.randint(1, 100, 12)

# Display original array
print("Original Array:\n", arr)

# Sort the array
sorted_arr = np.sort(arr)
print("\nSorted Array:\n", sorted_arr)

# Reshape the array into 3x4 matrix
matrix_3x4 = sorted_arr.reshape(3, 4)
print("\nReshaped Matrix (3x4):\n", matrix_3x4)

# Reshape the array into 4x3 matrix
matrix_4x3 = sorted_arr.reshape(4, 3)
print("\nReshaped Matrix (4x3):\n", matrix_4x3)