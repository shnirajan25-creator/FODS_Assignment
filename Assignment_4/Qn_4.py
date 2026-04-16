import numpy as np   # Import NumPy library

# Function to take matrix input from user
def input_matrix(rows, cols, name):
    print(f"\nEnter elements for {name} ({rows}x{cols}):")
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Enter element [{i}][{j}]: "))
            row.append(val)
        matrix.append(row)
    return np.array(matrix)

try:
    # Input dimensions for first matrix
    r1 = int(input("Enter number of rows for Matrix A: "))
    c1 = int(input("Enter number of columns for Matrix A: "))

    # Input dimensions for second matrix
    r2 = int(input("\nEnter number of rows for Matrix B: "))
    c2 = int(input("Enter number of columns for Matrix B: "))

    # Input matrices
    A = input_matrix(r1, c1, "Matrix A")
    B = input_matrix(r2, c2, "Matrix B")

    print("\nMatrix A:\n", A)
    print("\nMatrix B:\n", B)

    # Addition and Subtraction (same dimension required)
    if r1 == r2 and c1 == c2:
        print("\nAddition of matrices:\n", A + B)
        print("\nSubtraction of matrices (A - B):\n", A - B)
    else:
        raise ValueError("Addition and Subtraction require matrices of same dimensions.")

    # Multiplication (c1 must equal r2)
    if c1 == r2:
        print("\nMultiplication of matrices (A x B):\n", np.dot(A, B))
    else:
        raise ValueError("Multiplication requires number of columns of A = rows of B.")

except ValueError as e:
    print("\nError:", e)