# ============================================================
# Question 39 | Hard
# Topic: Functions, loops, and conditions
# ============================================================
#
# Question:
# Build a command-line chatbot. Keep asking for input until the user types bye. Rules: if the message contains hello or hi, reply Hello! How can I help you? If it contains python, reply Python is a programming language. If it contains genai, reply GenAI is used to generate new content. If it contains bye, reply Goodbye! Have a great day. Otherwise reply Sorry, I don't understand that. Convert the user message to lowercase before checking.
#
# Input:
# hello
# python
# java
# bye
#
# Output:
# Welcome to Python Chatbot!
# Type 'bye' to exit.
# You: hello
# Bot: Hello! How can I help you?
# You: python
# Bot: Python is a programming language.
# You: java
# Bot: Sorry, I don't understand that.
# You: bye
# Bot: Goodbye! Have a great day.
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def chatbot_response(user_input):
    # Return the chatbot reply for user_input.

    if "hi" in user_input or "hello" in user_input:
        return "Bot: Hi Santosh How can i help you?"
    
    elif "python" in user_input:
            return "Python is a programming language"

    elif "genai" in user_input:
        return "GenAI is used to generate new content"
                
    elif "bye" in user_input:
        return "Goodbye! have a great day."
    else:
        return "Sorry! i dont understand that."
    


class Main:
    def run(self):
        # Print the welcome lines, loop until bye, print each bot reply.


        while True:
            message = input("You: ").lower()
            reply = chatbot_response(message)
            print("Bot: ", reply)

            if "bye" in message:
                break
            with open("chat_history.txt", 'a') as file:
                file.write(f"You: {message}\n")
                file.write(f"Bot:{reply}\n")
                

        


                            

        


if __name__ == "__main__":
    Main().run()