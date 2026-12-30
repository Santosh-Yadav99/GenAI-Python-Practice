# ============================================================
# Question 08 | Easy
# Topic: Strings and loops
# ============================================================
#
# Question:
# Accept a sentence and count how many vowels it contains. Treat uppercase and lowercase vowels as the same. Vowels are a, e, i, o, u.
#
# Input:
# GenAI with Python
#
# Output:
# Vowels: 5
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def count_vowels(sentence):
    # Return the number of vowels in sentence.
    vowels = 'aeiou'
    
    # santosh

    length = len(sentence)
    count = 0

    print(length)

    for i  in range(0, length):

        if sentence[i] in vowels:
            count += 1

    return count

        
     




class Main:
    def run(self):

        user_input = input("Enter Sentence: ")

        result = count_vowels(user_input)
        print(result);


if __name__ == "__main__":
    Main().run()