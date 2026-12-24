import argparse
import sys
import html

def main(args):
    try:
        user_input = args.input
        escaped_input = html.escape(user_input)
        print(f'<html><body><h1>{escaped_input}</h1></body></html>')
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example XSS attack vulnerability')
    parser.add_argument('input', help='User input to display')
    args = parser.parse_args()
    main(args)
