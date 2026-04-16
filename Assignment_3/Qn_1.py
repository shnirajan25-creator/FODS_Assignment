# Import the csv module to handle CSV files
import csv

# File name
filename = "records.csv"

try:
    # Open the CSV file in read mode
    with open(filename, mode='r', newline='') as file:
        # Create a CSV reader object
        reader = csv.DictReader(file)
        
        # Display the contents of the CSV file
        print("Contents of the file:\n")
        for row in reader:
            # Accessing each field and printing it
            print(f"Student Name: {row['student_name']}, Roll No: {row['roll_no']}, "
                  f"Program: {row['program']}, Year: {row['year']}, Group: {row['group']}")
            
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")