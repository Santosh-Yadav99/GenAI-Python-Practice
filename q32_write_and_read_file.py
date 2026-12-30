# ============================================================
# Question 32 | Medium
# Topic: File handling
# ============================================================
#
# Question:
# Create a file named notes.txt in the same folder as this script. Write the line Learning Python into it, then read the file and print its contents.
#
# Input:
# No input required.
#
# Output:
# Learning Python
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def write_notes(path, text):
    # Write text into the file at path.
    file = open(path, "w")
    file.write(text)
    file.close()
    


def read_notes(path):
    # Read and return the file contents.
    file = open(path, "r")
    content = file.read()
    file.close()
    return content

    


class Main:
    def run(self):
        # Write Learning Python to notes.txt, then read and print it.

        write_notes("notes.txt","Learning Python")
        content = read_notes("notes.txt")
        print(content)



if __name__ == "__main__":
    Main().run()