# ============================================================
# Question 20 | Easy
# Topic: Arithmetic
# ============================================================
#
# Question:
# Accept the length and width of a rectangle and print its area.
#
# Input:
# 5
# 4
#
# Output:
# Area: 20
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def rectangle_area(length, width):
    # Return the area of the rectangle.
    
    area_of_rectangle = length*width
    return area_of_rectangle
    


class Main:
    def run(self):
        # Accept length and width, call rectangle_area, print the result.
        length = int(input("Enter Length: "))
        width = int(input("Enter Width: "))
        result = rectangle_area(length, width)
        print(result)


if __name__ == "__main__":
    Main().run()