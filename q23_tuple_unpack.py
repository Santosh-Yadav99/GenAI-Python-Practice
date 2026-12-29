# ============================================================
# Question 23 | Easy
# Topic: Tuples and unpacking
# ============================================================
#
# Question:
# Create a tuple point = (10, 20). Unpack it into x and y, then print both values.
#
# Input:
# No input required.
#
# Output:
# x = 10
# y = 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def unpack_point(point):
    # Unpack the tuple and return x and y.
    x, y = point
    return f"x: {x} y: {y}" 


class Main:
    def run(self):
        # Create point = (10, 20), call unpack_point, print x and y.
     point = (10,20)
     result =  unpack_point(point)
     print(result)
        


if __name__ == "__main__":
    Main().run()