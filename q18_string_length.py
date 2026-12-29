# ============================================================
# Question 18 | Easy
# Topic: Strings
# ============================================================
#
# Question:
# Accept a string and print its length.
#
# Input:
# GenAI
#
# Output:
# Length: 5
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def string_length(text):
    # Return the length of text.
    text_len = len(text)
    print(f"Length of string is: {text_len}")
    


class Main:
    def run(self):
        # Accept a string, call string_length, print the result.
        user_input = input("Enter String: ")
        string_length(user_input)


if __name__ == "__main__":
    Main().run()