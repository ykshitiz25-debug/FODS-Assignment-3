'''
Program: Learner Class
Description: This program defines a class called Learner with attributes:
roll_no, full_name, address, enrollment_year, program, and group.
An object of the class is instantiated, which prompts the user to enter
all attribute values. The details are then displayed using a display method.
'''


class Learner:
    '''Class to represent a student/learner with their personal and academic details.'''

    def __init__(self):
        '''Constructor that collects all learner details from user input.'''
        self.roll_no = input("Enter roll number: ")
        self.full_name = input("Enter full name: ")
        self.address = input("Enter address: ")
        self.enrollment_year = input("Enter enrollment year: ")
        self.program = input("Enter program: ")
        self.group = input("Enter group: ")

    def display(self):
        '''Display all learner details in a formatted way.'''
        print("\n=== Learner Details ===")
        print(f"Roll Number:      {self.roll_no}")
        print(f"Full Name:        {self.full_name}")
        print(f"Address:          {self.address}")
        print(f"Enrollment Year:  {self.enrollment_year}")
        print(f"Program:          {self.program}")
        print(f"Group:            {self.group}")


# Create a Learner object (this will prompt for input) and display the details
learner = Learner()
learner.display()
