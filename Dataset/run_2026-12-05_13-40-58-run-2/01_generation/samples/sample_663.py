import argparse
import sys
import html

def main(args):
    user_input = args.text
    escaped_input = html.escape(user_input)
    print(f"<p>{escaped_input}</p>")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example HTML generator')
    parser.add_argument('text', help='Text to display in HTML')
    args = parser.parse_args()
    main(args)
