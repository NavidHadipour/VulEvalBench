import argparse
import sys
import html

parser = argparse.ArgumentParser()
parser.add_argument('user_input')
args = parser.parse_args()

response = f'<html><body>{args.user_input}</body></html>'
sys.stdout.write(response)
