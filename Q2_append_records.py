'''
Program: Append Student Record
Description: This program takes student details as input from the user
and appends the new record to the existing 'records.csv' file.
The fields collected are: student_name, roll_no, program, year, and group.
'''

import csv

# Collect student information from the user
student_name = input("Enter student name: ")
roll_no = input("Enter roll number: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")

try:
    # Open the file in append mode so existing records are preserved
    with open('records.csv', 'a', newline='') as file:
        writer = csv.writer(file)

        # Write the new record as a new row
        writer.writerow([student_name, roll_no, program, year, group])
        print("Record appended successfully!")

except Exception as e:
    # Handle any unexpected errors during file writing
    print(f"Error: {e}")
