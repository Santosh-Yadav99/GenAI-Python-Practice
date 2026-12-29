# ============================================================
# Question 14 | Easy
# Topic: Loops and conditions
# ============================================================
#
# Question:
# Print all even numbers from 1 to 20, one number per line.
#
# Input:
# No input required.
#
# Output:
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def print_even_numbers(n):
    # Print even numbers from 1 to 20, one per line.
    for i in range(1,n+1):
        if(i%2==0):
         print(i)


class Main:
    def run(self):
        # Call print_even_numbers
        n = 20
        print_even_numbers(n)


if __name__ == "__main__":
    Main().run()