# ============================================================
# Question 22 | Easy
# Topic: Lists
# ============================================================
#
# Question:
# Accept five student names, store them in a list, and print the list.
#
# Input:
# Rahul
# Samay
# Amit
# Karan
# Tanmay
#
# Output:
# ['Rahul', 'Samay', 'Amit', 'Karan', 'Tanmay']
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def build_student_list(names):
    # Return a list of student names.
    return names
    


class Main:
    def run(self):
        # Accept five names, call build_student_list, print the list.
        students = []
        for i in range(5):
            name = input("Enter student name: ")
            students.append(name)

        result = build_student_list(students)
        print(result)


if __name__ == "__main__":
    Main().run()