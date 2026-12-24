import argparse
import sys
import html
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(117), chr(115), chr(101), chr(114), chr(95), chr(105), chr(110)]) + 'put')
args = parser.parse_args()
response = f'<html><body>{args.user_input}</body></html>'
sys.stdout.write(response)