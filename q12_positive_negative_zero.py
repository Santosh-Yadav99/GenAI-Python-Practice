# ============================================================
# Question 12 | Easy
# Topic: Conditions
# ============================================================
#
# Question:
# Accept an integer and print whether it is Positive, Negative, or Zero.
#
# Input:
# -3
#
# Output:
# Negative
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def classify_number(n):
    # Return Positive, Negative, or Zero.
    if(n<0):
        return "Negative"
    elif(n>0):
        return "Positive"
    else:
        return "Zero"


class Main:
    def run(self):
        # Accept an integer, call classify_number, print the result.
        user_num_input = int(input("Enter Number: "))
        output = classify_number(user_num_input)
        print(f"o/p: {output}")


if __name__ == "__main__":
    Main().run()