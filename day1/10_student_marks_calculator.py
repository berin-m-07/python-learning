# Day 1 - Python Basics
# Program 10: Student Marks Calculator

# Get student details
student_name = input("Enter student name: ")

# Get marks for five subjects
subject1 = float(input("Enter marks for Subject 1: "))
subject2 = float(input("Enter marks for Subject 2: "))
subject3 = float(input("Enter marks for Subject 3: "))
subject4 = float(input("Enter marks for Subject 4: "))
subject5 = float(input("Enter marks for Subject 5: "))

# Calculate total and average
total = subject1 + subject2 + subject3 + subject4 + subject5
average = total / 5

# Calculate percentage
percentage = (total / 500) * 100

# Display student results
print("\n----- STUDENT MARKS REPORT -----")
print("Student Name:", student_name)
print("Total Marks:", total, "/ 500")
print("Average:", average)
print(f"Percentage: {percentage:.2f}%")

# Check pass or fail
if subject1 >= 50 and subject2 >= 50 and subject3 >= 50 and subject4 >= 50 and subject5 >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")