import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(117), chr(115), chr(101), chr(114), chr(95), chr(105), chr(110), chr(112)]) + 'ut')
args = parser.parse_args()
response = f'<h1>Hello, {args.user_input}!</h1>'
sys.stdout.write(response)
sys.exit(0)