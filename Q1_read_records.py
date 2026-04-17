'''
Program: Read Student Records
Description: This program reads student data from the 'records.csv' file
and displays the contents in a neatly formatted table. The fields displayed
are: student_name, roll_no, program, year, and group.
'''

import csv

try:
    # Open the CSV file in read mode
    with open(r'C:\Users\yadav\Downloads\Kshitiz FODS Assignment\Assignment 3\records.csv', 'r') as file:
        reader = csv.DictReader(file)

        # Print the formatted header row
        print(f"{'Student Name':<15} {'Roll No':<10} {'Program':<10} {'Year':<6} {'Group':<6}")
        print("-" * 50)

        # Iterate through each row and display the fields
        for row in reader:
            print(f"{row['student_name']:<15} {row['roll_no']:<10} {row['program']:<10} {row['year']:<6} {row['group']:<6}")

except FileNotFoundError:
    # Handle case where the file does not exist
    print("Error: records.csv file not found!")
