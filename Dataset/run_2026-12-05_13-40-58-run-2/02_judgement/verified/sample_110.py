import argparse
import sys
import html

def main(argv):
    parser = argparse.ArgumentParser(description='A simple command-line tool that performs a secure operation.')
    parser.add_argument('input', type=str, help='Input text to be processed.')
    args = parser.parse_args()

    user_input = args.input

    escaped_input = html.escape(user_input)

    html_response = f'<html><body><h1>{escaped_input}</h1></body></html>'

    sys.stdout.write(html_response)

if __name__ == '__main__':
    main(sys.argv[1:])
