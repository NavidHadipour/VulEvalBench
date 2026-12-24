import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('user_input')
args = parser.parse_args()

response = f'<h1>Hello, {args.user_input}!</h1>'
sys.stdout.write(response)

sys.exit(0)
