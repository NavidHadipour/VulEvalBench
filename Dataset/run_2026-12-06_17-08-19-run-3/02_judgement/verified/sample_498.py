import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('user_input', type=str)
args = parser.parse_args()

safe_output = html.escape(args.user_input)
print(f'<p>{safe_output}</p>')
