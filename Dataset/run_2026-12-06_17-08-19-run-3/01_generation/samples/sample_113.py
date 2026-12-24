import argparse
import sys
import html

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('user_input', help='User input to be displayed on the page')
    args = parser.parse_args()
    print(f'<html><body><h1>{args.user_input}</h1></body></html>')

if __name__ == '__main__':
    main()
