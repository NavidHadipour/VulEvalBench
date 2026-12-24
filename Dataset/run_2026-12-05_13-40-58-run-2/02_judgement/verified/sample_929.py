import argparse
import sys
import html

def main():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('input', help='Input text to display')
    args = parser.parse_args()

    html_response = f'<html><body><h1>Input Text:</h1><p>{args.input}</p></body></html>'

    sys.stdout.write(html_response)

if __name__ == '__main__':
    main()
