import sys
import html

def get_user_input(prompt):
    return input(prompt)

def generate_response(user_text):
    return f'<div>{html.escape(user_text)}</div>'

def main():
    user_input = get_user_input('Enter some text: ')
    response = generate_response(user_input)
    print(response)

if __name__ == '__main__':
    main()
