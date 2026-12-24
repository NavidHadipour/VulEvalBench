import sys
import html

def process_input(user_input):
    response = f'<html><body>{user_input}</body></html>'
    print(response)

def main():
    user_input = sys.argv[1]
    process_input(user_input)

if __name__ == '__main__':
    main()

main()

sys.exit(0)
