# ============================================================
# Question 17 | Easy
# Topic: Strings and conditions
# ============================================================
#
# Question:
# Accept a word and print Palindrome if it reads the same forwards and backwards. Otherwise print Not a palindrome. Comparison is case-sensitive.
#
# Input:
# madam
#
# Output:
# Palindrome
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def is_palindrome(word):
    # Return True if word is a palindrome, otherwise False.
    n = len(word)
    rev_string = ""
    for i in range(n):

        rev_string = word[i] + rev_string
    

    if(word == rev_string):
        return True
    else:
        return False
         


class Main:
    def run(self):
        # Accept a word, call is_palindrome, print the result.
        user_input = input("Enter String: ")
        result = is_palindrome(user_input)
        print(result)
        


if __name__ == "__main__":
    Main().run()