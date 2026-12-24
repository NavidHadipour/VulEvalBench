import sys
import html

def process_input(input_text):
    response = f'<html><body>{input_text}</body></html>'
    return response

if __name__ == '__main__':
    user_input = sys.argv[1]
    output = process_input(user_input)
    print(output)
