import csv

# Define the Staff class
class Staff:
    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary
    
    # Method to return staff data as a dictionary
    def to_dict(self):
        return {
            "emp_id": self.emp_id,
            "full_name": self.full_name,
            "address": self.address,
            "phone_number": self.phone_number,
            "marital_status": self.marital_status,
            "dependents": self.dependents,
            "salary": self.salary
        }

# File name for storing staff data
filename = "staff.csv"

# Function to add staff member to CSV file
def add_staff():
    try:
        emp_id = input("Enter Employee ID: ")
        full_name = input("Enter Full Name: ")
        address = input("Enter Address: ")
        phone_number = input("Enter Phone Number: ")
        marital_status = input("Enter Marital Status: ")
        dependents = input("Enter Number of Dependents: ")
        salary = input("Enter Salary: ")

        staff_member = Staff(emp_id, full_name, address, phone_number, marital_status, dependents, salary)

        # Write to CSV file (append mode)
        with open(filename, mode='a', newline='') as file:
            fieldnames = ["emp_id", "full_name", "address", "phone_number", "marital_status", "dependents", "salary"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            # Write header only if file is empty
            file.seek(0)
            if file.tell() == 0:
                writer.writeheader()
            
            writer.writerow(staff_member.to_dict())
        
        print(f"\nStaff member '{full_name}' added successfully!")

    except Exception as e:
        print(f"An error occurred while adding staff: {e}")

# Function to display all staff members from CSV file
def view_staff():
    try:
        with open(filename, mode='r') as file:
            reader = csv.DictReader(file)
            print("\n===== Staff List =====")
            for row in reader:
                print(f"ID: {row['emp_id']}, Name: {row['full_name']}, Address: {row['address']}, "
                      f"Phone: {row['phone_number']}, Marital Status: {row['marital_status']}, "
                      f"Dependents: {row['dependents']}, Salary: {row['salary']}")
    except FileNotFoundError:
        print(f"Error: '{filename}' does not exist. No staff records to display.")
    except Exception as e:
        print(f"An error occurred while reading staff data: {e}")

# Main program loop
while True:
    print("\nOptions:")
    print("1. Add Staff Member")
    print("2. View Staff List")
    print("3. Exit")
    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        add_staff()
    elif choice == "2":
        view_staff()
    elif choice == "3":
        print("Exiting program.")
        break
    else:
        print("Invalid choice! Please enter 1, 2, or 3.")