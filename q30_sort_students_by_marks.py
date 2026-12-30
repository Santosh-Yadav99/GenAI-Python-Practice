# ============================================================
# Question 30 | Medium
# Topic: Lists of dictionaries
# ============================================================
#
# Question:
# Given a list of student dictionaries, sort them by marks from highest to lowest and print each name with marks.
#
# Input:
# No input required.
# Use:
# students = [
#   {"name": "Rahul", "marks": 78},
#   {"name": "Amit", "marks": 91},
#   {"name": "Karan", "marks": 85},
# ]
#
# Output:
# Amit: 91
# Karan: 85
# Rahul: 78
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def sort_students_by_marks(students):
    # Return students sorted by marks from highest to lowest.

    
    n = len(students)

    for i in range(n):
         for j in range(0,n-1-i):
              if(students[j]["marks"]<students[j+1]["marks"]):
                   
                   students[j],students[j+1] = students[j+1],students[j]

                   
                  
    return students





        

              
        



class Main:
    def run(self):
        # Create the given student list, call sort_students_by_marks, print the result.
          students = [
     {"name": "Rahul", "marks": 78},
     {"name": "Amit", "marks": 91},
     {"name": "Karan", "marks": 85},
    ]
          result = sort_students_by_marks(students)
          print(result)
        


if __name__ == "__main__":
    Main().run()