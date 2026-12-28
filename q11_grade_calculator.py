# ============================================================
# Question 11 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept marks as an integer. Print Grade A if marks >= 90, Grade B if marks >= 75, otherwise Fail.
#
# Input:
# 82
#
# Output:
# Grade B
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def grade(marks):
    # Return Grade A, Grade B, or Fail.
    if marks >= 90:
      return "A"
    elif marks >=75:
        return "B"
    else:
        return "Fail"


class Main:
    def run(self):
        # Accept marks, call grade, print the result.
        user_marks_input = int(input("Enter Your Marks: "))
        output = grade(user_marks_input)
        print(output)


if __name__ == "__main__":
    Main().run()