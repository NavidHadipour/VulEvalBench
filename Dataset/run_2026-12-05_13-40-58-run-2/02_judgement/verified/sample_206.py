import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

parser = argparse.ArgumentParser(description='Process some integers')
parser.add_argument('numbers', type=int, nargs='+', help='an integer for the accumulator')
parser.add_argument('--debug', action='store_true', help='print debug information')

args = parser.parse_args()

accumulator = 0

for number in args.numbers:
    accumulator += number

logging.info(f'Processed numbers: {args.numbers}, Accumulator: {accumulator}')

print(f'The sum of {args.numbers} is {accumulator}')
