import module1

#data
print("Student List:", module1.students)

#function
module1.display_college()

#  class
student1 = module1.Student(
    "Arun",
    101,
    "Computer Science"
)

# Call class method
student1.display_details()
