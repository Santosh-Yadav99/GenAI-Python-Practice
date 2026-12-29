# ============================================================
# Question 19 | Easy
# Topic: Variables
# ============================================================
#
# Question:
# Accept two integers into variables a and b, swap their values, and print the swapped values.
#
# Input:
# 3
# 8
#
# Output:
# a = 8
# b = 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def swap_numbers(a, b):
    # Return the swapped values.

    temp = a
    a = b
    b = temp
    print(f"a is: {a} b is: {b}")


class Main:
    def run(self):
        # Accept two integers, call swap_numbers, print the swapped values.
        a = int(input("Enter number a: "))
        b = int(input("Enter number b: "))
        swap_numbers(a,b)


if __name__ == "__main__":
    Main().run()