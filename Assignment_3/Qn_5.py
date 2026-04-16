# Define the Learner class
class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        # Initialize all attributes
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group
    
    # Method to display learner details
    def display_details(self):
        print("\n===== Learner Details =====")
        print(f"Roll Number: {self.roll_no}")
        print(f"Full Name: {self.full_name}")
        print(f"Address: {self.address}")
        print(f"Enrollment Year: {self.enrollment_year}")
        print(f"Program: {self.program}")
        print(f"Group: {self.group}")

# Take input from the user
roll_no = input("Enter Roll Number: ")
full_name = input("Enter Full Name: ")
address = input("Enter Address: ")
enrollment_year = input("Enter Enrollment Year: ")
program = input("Enter Program: ")
group = input("Enter Group: ")

# Instantiate a Learner object
learner = Learner(roll_no, full_name, address, enrollment_year, program, group)

# Display the details
learner.display_details()