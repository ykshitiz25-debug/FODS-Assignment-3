'''
Program: Calculator with CSV Logging
Description: This program accepts a list of integers from the user, performs
addition, subtraction, multiplication, and division on the first two numbers,
and saves the results into a CSV file named with the current date and time.
The program continues until the user chooses to exit, then displays the
full contents of the file in a formatted way.
'''

import csv
import os
from datetime import datetime

# Generate a unique filename using the current date and time
filename = f"calc_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

# Write the CSV header immediately when the file is first created
with open(filename, 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'Numbers', 'Operation', 'Result'])

# Keep looping until the user decides to stop
while True:
    nums = list(map(int, input("Enter numbers separated by space: ").split()))

    # Ensure at least two numbers are provided for operations
    if len(nums) < 2:
        print("Need at least 2 numbers")
        continue

    a, b = nums[0], nums[1]

    # Perform all four arithmetic operations
    results = {
        'Addition': a + b,
        'Subtraction': a - b,
        'Multiplication': a * b,
        'Division': a / b if b != 0 else "Undefined"  # Avoid division by zero
    }

    # Append each operation result as a new row in the CSV file
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        for op, res in results.items():
            writer.writerow([datetime.now().strftime('%Y-%m-%d %H:%M:%S'), f"{a}, {b}", op, res])

    # Ask user if they want to continue
    cont = input("Continue? (yes/no): ").lower()
    if cont != 'yes':
        break

# Display the full file contents after the user exits
print("\n=== File Contents ===")
with open(filename, 'r') as file:
    print(file.read())
