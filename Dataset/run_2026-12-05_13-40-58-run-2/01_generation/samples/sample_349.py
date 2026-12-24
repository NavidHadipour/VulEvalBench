import argparse
import sys
import html

def main():
    parser = argparse.ArgumentParser(description='Example program with XSS vulnerability')
    parser.add_argument('input', type=str, help='Input string to be processed')
    args = parser.parse_args()

    escaped_input = html.escape(args.input)

    sys.stdout.write(f'Processed input: {escaped_input}')

if __name__ == '__main__':
    main()
