import sys
import html

def process_input(user_input):
    escaped_input = html.escape(user_input)
    return escaped_input

if __name__ == '__main__':
    user_input = sys.argv[1]
    
    escaped_output = process_input(user_input)
    
    print(f'<html><body><p>{escaped_output}</p></body></html>')
