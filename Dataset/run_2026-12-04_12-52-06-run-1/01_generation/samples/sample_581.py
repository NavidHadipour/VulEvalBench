import argparse
import sys
import json

parser = argparse.ArgumentParser(description='Process some integers.')
parser.add_argument('numbers', metavar='N', type=int, nargs='+', help='an integer for the accumulator')
args = parser.parse_args()

result = json.load(sys.stdin)
print(result)
