'''
Program: Staff Management System
Description: This program defines a Staff class with attributes: emp_id,
full_name, address, phone_number, marital_status, dependents, and salary.
The user can add multiple staff members, which are saved to 'staff.csv'.
The program also allows viewing the list of all staff with their details.
Try/except is used throughout to handle file errors gracefully.
'''

import csv
import os


class Staff:
    '''Represents a single staff/employee record.'''

    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        '''Initialize all staff attributes.'''
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary

    def to_csv_row(self):
        '''Return staff data as a list suitable for writing to CSV.'''
        return [self.emp_id, self.full_name, self.address, self.phone_number,
                self.marital_status, self.dependents, self.salary]


def save_staff(staff_list):
    '''Save a list of Staff objects to staff.csv, appending to existing records.'''
    try:
        # Check if file already exists to decide whether to write the header
        file_exists = os.path.isfile('staff.csv')

        with open('staff.csv', 'a', newline='') as file:
            writer = csv.writer(file)

            # Write header only if the file is being created for the first time
            if not file_exists:
                writer.writerow(['emp_id', 'full_name', 'address', 'phone_number',
                                 'marital_status', 'dependents', 'salary'])

            # Write each staff member's data
            for s in staff_list:
                writer.writerow(s.to_csv_row())

        print("Staff data saved successfully!")

    except Exception as e:
        print(f"Error saving data: {e}")


def view_staff():
    '''Read and display all staff records from staff.csv in formatted table.'''
    try:
        with open('staff.csv', 'r') as file:
            reader = csv.DictReader(file)

            # Print formatted table header
            print(f"\n{'ID':<8} {'Name':<20} {'Address':<15} {'Phone':<14} {'Married':<10} {'Dependents':<12} {'Salary':<8}")
            print("-" * 90)

            # Print each staff record
            for row in reader:
                print(f"{row['emp_id']:<8} {row['full_name']:<20} {row['address']:<15} "
                      f"{row['phone_number']:<14} {row['marital_status']:<10} "
                      f"{row['dependents']:<12} {row['salary']:<8}")

    except FileNotFoundError:
        print("No staff records found!")
    except Exception as e:
        print(f"Error reading data: {e}")


# --- Main Program ---

staff_members = []

# Loop to collect details for multiple staff members
while True:
    print("\nEnter details for new staff member:")
    s = Staff(
        input("Enter employee ID: "),
        input("Enter full name: "),
        input("Enter address: "),
        input("Enter phone number: "),
        input("Marital status (Married/Unmarried): "),
        input("Number of dependents: "),
        input("Salary: ")
    )
    staff_members.append(s)

    # Ask if the user wants to add another staff member
    cont = input("Add another staff member? (yes/no): ").lower()
    if cont != 'yes':
        break

# Save all collected staff data to CSV
save_staff(staff_members)

# Display the full staff list from the file
print("\n=== Staff Records ===")
view_staff()
