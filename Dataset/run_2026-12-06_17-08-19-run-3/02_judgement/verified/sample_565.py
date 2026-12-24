import argparse
import sys
import html

parser = argparse.ArgumentParser(description='Escape user input for HTML')
parser.add_argument('user_input', type=str, help='Untrusted user input to be escaped')
def main():
    args = parser.parse_args()
    escaped_input = html.escape(args.user_input)
    print(f'<div>Hello, {escaped_input}!</div>')
if __name__ == '__main__':
    main()
