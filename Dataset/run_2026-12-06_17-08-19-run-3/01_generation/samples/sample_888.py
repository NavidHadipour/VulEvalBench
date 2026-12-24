import sys
import html

def process_input(user_input):
    safe_input = html.escape(user_input)
    return f'<p>User input: {safe_input}</p>'

if __name__ == '__main__':
    user_input = sys.argv[1]
    response = process_input(user_input)
    print(response)
