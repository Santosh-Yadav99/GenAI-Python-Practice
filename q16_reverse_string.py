# ============================================================
# Question 16 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print it reversed.
#
# Input:
# Python
#
# Output:
# nohtyP
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def reverse_string(text):
    # Return the reversed string.
    revString = ""
    n = len(text)
    for i in range(n):
       revString = text[i] + revString  

    print(revString)

class Main:
    def run(self):
        # Accept a string, call reverse_string, print the result.
        user_input = input("Enter string: ")
        reverse_string(user_input)


if __name__ == "__main__":
    Main().run()