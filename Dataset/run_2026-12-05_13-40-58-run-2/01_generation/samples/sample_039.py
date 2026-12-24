import sys
import html

if __name__ == '__main__':
    user_input = sys.argv[1]

    sanitized_input = html.escape(user_input)

    html_content = f'<html><body><h1>Welcome, {sanitized_input}!</h1></body></html>'

    print(html_content)
