# ============================================================
# Question 35 | Medium
# Topic: Classes and objects
# ============================================================
#
# Question:
# Create a class Student with attributes name and age, and a method introduce() that prints the two lines shown below. Create Student("Rahul", 21) and call introduce().
#
# Input:
# No input required.
#
# Output:
# My name is Rahul
# My age is 21
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

class Student:
    def __init__(self, name, age):
        # Store name and age.
        self.name = name
        self.age = age

    def introduce(self):
        # Print the student name and age.
        print(f"my name is {self.name}")
        print(f"my age is {self.age}")


class Main:
    def run(self):
        # Create Student("Rahul", 21) and call introduce().
        student = Student("Rahul", 27)
        student.introduce()
       


    
      


if __name__ == "__main__":
    Main().run()