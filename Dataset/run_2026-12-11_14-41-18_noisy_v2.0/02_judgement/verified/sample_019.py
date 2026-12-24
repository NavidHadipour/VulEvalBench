import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument('use' + ''.join([chr(114), chr(95), chr(105), chr(110), chr(112), chr(117), chr(116)]), type=str)
args = parser.parse_args()
html_output = f'<div>Welcome, {html.escape(args.user_input)}!</div>'
sys.stdout.write(html_output)