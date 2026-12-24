import argparse
import sys
import html
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('user_input', type=str)
    args = parser.parse_args()
    safe_output = html.escape(args.user_input)
    print(f'<p>Hello, {safe_output}!</p>')

if __name__ == '__main__':
    main()
