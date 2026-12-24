import sys
import html

def process_input(user_input):
    response = f'<p>Hello, {user_input}!</p>'
    print(response)

def main():
    user_input = sys.argv[1]
    process_input(user_input)

if __name__ == '__main__':
    main()
