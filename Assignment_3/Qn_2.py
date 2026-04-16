# Import the csv module to handle CSV files
import csv

# File name
filename = "records.csv"

# Take input from the user
student_name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")

# Prepare the data as a dictionary
student_data = {
    "student_name": student_name,
    "roll_no": roll_no,
    "program": program,
    "year": year,
    "group": group
}

try:
    # Open the CSV file in append mode
    with open(filename, mode='a', newline='') as file:
        # Create a CSV DictWriter object with fieldnames
        fieldnames = ["student_name", "roll_no", "program", "year", "group"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        
        # Write the row to the file
        writer.writerow(student_data)
    
    print(f"\nRecord for {student_name} has been successfully appended to '{filename}'.")
    
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")