

# data
college_name = "ABC Engineering College"
students = ["Arun", "Priya", "Rahul", "Sneha"]

# Function
def display_college():
    print("College Name:", college_name)

# Class
class Student:
    def __init__(self, name, roll_no, department):
        self.name = name
        self.roll_no = roll_no
        self.department = department

    def display_details(self):
        print("Student Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Department:", self.department)
