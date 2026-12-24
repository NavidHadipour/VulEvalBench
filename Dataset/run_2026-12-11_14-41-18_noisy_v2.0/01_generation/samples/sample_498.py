import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(117), chr(115)]) + ''.join([chr(101), chr(114), chr(95), chr(105), chr(110), chr(112), chr(117), chr(116)]), type=str)
args = parser.parse_args()
safe_output = html.escape(args.user_input)
print(f'<p>{safe_output}</p>')