import argparse
import sys
import html

def main(argv):
    parser = argparse.ArgumentParser(description='Simple command-line tool with XSS vulnerability')
    parser.add_argument('--input', required=True, help='Input text to be displayed in the HTML response')
    args = parser.parse_args()

    html_response = f'<h1>{args.input}</h1>'

    print(html_response)

if __name__ == '__main__':
    main(sys.argv[1:])
