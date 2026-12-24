import sys
import html

if len(sys.argv) != 2:
    print('Usage: script.py <input>', file=sys.stderr)
    sys.exit(1)

user_input = sys.argv[1]
escaped_input = html.escape(user_input)

print(f'<div>Hello, {escaped_input}!</div>')
