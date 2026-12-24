import argparse
import sys
import html


def get_user_input():
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=str)
    args = parser.parse_args()
    return args.input


def generate_html_content(user_input):
    safe_input = html.escape(user_input)
    return f'<div>Hello, {safe_input}!</div>'


def main():
    user_input = get_user_input()
    html_content = generate_html_content(user_input)
    print(html_content)

if __name__ == '__main__':
    main()
