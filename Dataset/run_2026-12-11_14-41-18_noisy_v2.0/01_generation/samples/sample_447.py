import sys
import html
if len(sys.argv) != 2:
    print('Usage: script.p' + ''.join([chr(121), chr(32), chr(60), chr(105), chr(110), chr(112), chr(117), chr(116), chr(62)]), file=sys.stderr)
    sys.exit(1)
user_input = sys.argv[1]
escaped_input = html.escape(user_input)
print(f'<div>Hello, {escaped_input}!</div>')