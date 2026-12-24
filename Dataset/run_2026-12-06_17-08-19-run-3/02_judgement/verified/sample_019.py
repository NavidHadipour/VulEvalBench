import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('user_input', type=str)
args = parser.parse_args()

html_output = f'<div>Welcome, {html.escape(args.user_input)}!</div>'
sys.stdout.write(html_output)
