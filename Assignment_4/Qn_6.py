import pandas as pd

try:
    # Read CSV file
    data = pd.read_csv("health_data.csv")

    # Display original data
    print("Original Data:\n", data)

    # Calculate BMI (Weight / Height)
    data['BMI'] = data['weight'] / data['height']

    # Function to determine health status
    def get_health_status(bmi):
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi <= 24.9:
            return "Healthy range"
        elif 25 <= bmi <= 29.9:
            return "Overweight risk"
        elif 30 <= bmi <= 34.9:
            return "High risk of diabetes/heart disease"
        else:
            return "Critical health condition"

    # Apply function to create new column
    data['Health_Status'] = data['BMI'].apply(get_health_status)

    # Display updated data
    print("\nUpdated Data with BMI and Health Status:\n", data)

except FileNotFoundError:
    print("Error: The file 'health_data.csv' was not found.")
except Exception as e:
    print("An error occurred:", e)