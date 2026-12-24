import sys
import html

def get_user_input():
    return input('Enter your name: ')

def display_greeting(name):
    print(f'<h1>Hello, {name}!</h1>')

if __name__ == '__main__':
    name = get_user_input()
    display_greeting(name)
