# ============================================================
# Question 05 | Easy
# Topic: if-elif-else
# ============================================================
#
# Question:
# Accept three integers and print the largest value.
#
# Input:
# 12
# 45
# 9
#
# Output:
# Largest: 45
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def largest_of_three(a, b, c):
    # Return the largest of the three numbers.
    if(a>=b and a>=c):
        return (f"{a} is greatest")
    elif (b>=a and b>=c):
        return (f"{b} is greatest")
    else:
        return (f"{c} is greatest")

    # second approach
    # return max(a,b,c)



class Main:
    def run(self):
        # Accept three integers, call largest_of_three, print the result.
        a = int(input("Enter number a: "))
        b = int(input("Enter number b: "))
        c = int(input("Enter number c: "))

        result = largest_of_three(a,b,c)
        print(result)


if __name__ == "__main__":
    Main().run()