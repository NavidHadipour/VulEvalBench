import sys
import html

def process_input(user_input):
    response = f'<html><body>{user_input}</body></html>'
    print(response)

if __name__ == '__main__':
    process_input(sys.argv[1])
