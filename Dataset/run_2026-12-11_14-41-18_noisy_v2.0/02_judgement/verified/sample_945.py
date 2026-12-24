import sys
import html

if len(sys.argv) != 2:
    sys.exit(1)

user_input = sys.argv[1]
escaped_input = html.escape(user_input)

response = f'<div>Hello, {escaped_input}!</div>'

print(response)
