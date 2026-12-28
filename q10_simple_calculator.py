# ============================================================
# Question 10 | Easy
# Topic: Operators and conditions
# ============================================================
#
# Question:
# Accept two numbers and an operator (+, -, *, /). Print the result of the operation.
#
# Input:
# 10
# 4
# *
#
# Output:
# 40
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def calculate(a, b, operator):
    # Return the result of a operator b.
    # a = 9
    # b = 6
    # operator = *
    # o/p = 54

    if operator == "+":
      calculation = a + b

    if operator =="-":
        calculation = a-b

    if operator == "*":
        calculation = a*b

    if operator == "/":
       calculation = a/b

    return calculation
         
    

    


class Main:
    def run(self):
        # Accept two numbers and an operator, call calculate, print the result.
        num1 = int(input("First Number: "))
        num2 = int(input("Second Number: "))
        operator = input("Enter the Operator(+,-,/,*): ")

        result = calculate(num1, num2, operator)
        print(f"o/p: {result}");


if __name__ == "__main__":
    Main().run()