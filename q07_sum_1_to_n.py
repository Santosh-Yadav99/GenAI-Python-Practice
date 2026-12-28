# ============================================================
# Question 07 | Easy
# Topic: Loops
# ============================================================
#
# Question:
# Accept an integer n and print the sum of all numbers from 1 to n.
#
# Input:
# 5
#
# Output:
# Sum: 15
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def sum_1_to_n(n):

    sum =0;

    # n=5 

    for i in range(1,n+1):
        sum += i

    return sum


class Main:
    def run(self):
        user_input  = int(input("Enter Number: "))

        result = sum_1_to_n(user_input)
        print(result)
        



if __name__ == "__main__":
    Main().run()


 
