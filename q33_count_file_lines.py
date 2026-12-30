# ============================================================
# Question 33 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named sample.txt with exactly these three lines: Python, GenAI, Assignment. Then read the file and print the number of lines.
#
# Input:
# No input required.
#
# Output:
# Lines: 3
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_sample_file(path):
    # Create sample.txt with the three required lines.
    file = open(path, "w")
    file.write("Python\nGenAI\nAssignment")
    file.close()


def count_file_lines(path):
    # Return the number of lines in the file.
    file = open(path, "r")
    content = file.read()
    file.close()
    
    count = content.splitlines()
    return len(count)



class Main:
    def run(self):
        # Create sample.txt, call count_file_lines, print the result.
        write_sample_file("sample.txt")
        total_lines = count_file_lines("sample.txt")
        print(total_lines)

        


if __name__ == "__main__":
    Main().run()