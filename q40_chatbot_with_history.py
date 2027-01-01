# ============================================================
# Question 40 | Hard
# Topic: Chatbot, files, and functions
# ============================================================
#
# Question:
# Extend the chatbot from Question 39. After every turn, append the user message and bot reply to chat_history.txt in this format: You: <message> then Bot: <reply>. Keep the same reply rules and stop when the user types bye.
#
# Input:
# hi
# bye
#
# Output:
# Welcome to Python Chatbot!
# Type 'bye' to exit.
# You: hi
# Bot: Hello! How can I help you?
# You: bye
# Bot: Goodbye! Have a great day.
#
# chat_history.txt contents:
# You: hi
# Bot: Hello! How can I help you?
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


def save_history(path, user_input, bot_reply):
    # Append the user message and bot reply to the history file.
     with open(path, 'a') as file:
      file.write(f"You: {user_input}\n")
      file.write(f"Bot:{bot_reply}\n")
    


class Main:
    def run(self):


        while True:
            message = input("You: ").lower()
            reply = chatbot_response(message)
            print("Bot: ", reply)

            if "bye" in message:
                break
            save_history("chat_history.txt", message, reply)
           
                

if __name__ == "__main__":
    Main().run()