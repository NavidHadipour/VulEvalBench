import sys
import html

def get_user_input():
    return input("Enter your name: ")

def display_message(name):
    message = f"Hello, {name}!"
    print(message)

if __name__ == "__main__":
    name = get_user_input()
    display_message(name)
