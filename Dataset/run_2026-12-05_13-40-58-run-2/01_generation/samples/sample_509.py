import argparse
import sys
import html

def main(args):
    user_input = args.input
    print(f'Hello, {user_input}!')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example script vulnerable to XSS')
    parser.add_argument('--input', type=str, help='User input to display')
    args = parser.parse_args()
    main(args)
