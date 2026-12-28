# ============================================================
# Question 09 | Easy
# Topic: Arithmetic operators
# ============================================================
#
# Question:
# Accept a temperature in Celsius and convert it to Fahrenheit using F = (C * 9 / 5) + 32.
#
# Input:
# 25
#
# Output:
# 77.0 F
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def celsius_to_fahrenheit(celsius):
    # Return the Fahrenheit value.

    C = celsius

    F = (C * 9 / 5) + 32

    return F


class Main:
    def run(self):
        # Accept Celsius, call celsius_to_fahrenheit, print the result.
        user_input = float(input("Enter Temp in Celsius: "))

        result = celsius_to_fahrenheit(user_input)
        print(f"{result:.2F} F")



if __name__ == "__main__":
    Main().run()