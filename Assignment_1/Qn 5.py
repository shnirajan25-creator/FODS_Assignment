# Input marks of 6 subjects
subject1 = float(input("Enter marks of subject 1: "))
subject2 = float(input("Enter marks of subject 2: "))
subject3 = float(input("Enter marks of subject 3: "))
subject4 = float(input("Enter marks of subject 4: "))
subject5 = float(input("Enter marks of subject 5: "))
subject6 = float(input("Enter marks of subject 6: "))

# Calculate total
total_marks = subject1 + subject2 + subject3 + subject4 + subject5 + subject6

# Calculate average
average_marks = total_marks / 6

# Calculate percentage
percentage = (total_marks / 600) * 100

# Determine grade
if percentage >= 85:
    grade = "Distinction"
elif percentage >= 70:
    grade = "First Division"
elif percentage >= 55:
    grade = "Second Division"
elif percentage >= 45:
    grade = "Third Division"
else:
    grade = "Fail"

# Display results
print("\nTotal Marks:", total_marks)
print("Average Marks:", average_marks)
print("Percentage:", percentage)
print("Grade:", grade)