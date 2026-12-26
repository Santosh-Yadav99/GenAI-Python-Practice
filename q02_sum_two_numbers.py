def add_numbers(a, b):
    # Return the sum of a and b.
    return a+b


class Main:
    def run(self):
        # Accept two integers, call add_numbers, print the result.
        a = int(input())
        b = int(input())

        result = add_numbers(a,b)
        print(result)



if __name__ == "__main__":
    Main().run()