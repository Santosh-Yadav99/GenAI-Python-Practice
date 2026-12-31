# ============================================================
# Question 38 | Hard
# Topic: HTTP APIs
# ============================================================
#
# Question:
# Send a GET request to https://jsonplaceholder.typicode.com/users/1 using the requests package. Print the HTTP status code and the user's name from the JSON response.
#
# Input:
# No input required.
#
# Output:
# Status: 200
# Name: Leanne Graham
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================
import requests
def fetch_user(url):
    # Send a GET request and return the response.
    respose = requests.get(url)
    return respose

 

    


class Main:
    def run(self):
        # Call fetch_user, print the status code and the user's name.
        data = fetch_user("https://jsonplaceholder.typicode.com/users/1")

        print(data.status_code)

        user = data.json()
        print(user["name"])


       

if __name__ == "__main__":
    Main().run()