import pandas as pd
import matplotlib.pyplot as plt

try:
    # Read CSV file
    data = pd.read_csv("health_data.csv")

    # Display first few rows
    print("Data Preview:\n", data.head())

    # Scatter plot: weight vs height
    plt.figure()
    plt.scatter(data['weight'], data['height'])
    plt.xlabel("Weight")
    plt.ylabel("Height")
    plt.title("Weight vs Height")
    plt.show()

    # Scatter plot: age vs weight
    plt.figure()
    plt.scatter(data['age'], data['weight'])
    plt.xlabel("Age")
    plt.ylabel("Weight")
    plt.title("Age vs Weight")
    plt.show()

    # Scatter plot: height vs age
    plt.figure()
    plt.scatter(data['height'], data['age'])
    plt.xlabel("Height")
    plt.ylabel("Age")
    plt.title("Height vs Age")
    plt.show()

    # Scatter plot: gender vs height
    plt.figure()
    plt.scatter(data['gender'], data['height'])
    plt.xlabel("Gender")
    plt.ylabel("Height")
    plt.title("Gender vs Height")
    plt.show()

    # Scatter plot: gender vs weight
    plt.figure()
    plt.scatter(data['gender'], data['weight'])
    plt.xlabel("Gender")
    plt.ylabel("Weight")
    plt.title("Gender vs Weight")
    plt.show()

except FileNotFoundError:
    print("Error: The file 'health_data.csv' was not found.")
except Exception as e:
    print("An error occurred:", e)