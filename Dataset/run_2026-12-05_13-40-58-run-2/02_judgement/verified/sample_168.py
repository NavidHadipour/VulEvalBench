import argparse
import sys
import logging
import traceback

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('--input', type=str, help='Input file path')
args = parser.parse_args()

try:
    with open(args.input, 'r') as file:
        data = file.read()

    if 'secret' in data:
        raise Exception('Sensitive data detected')

except Exception as e:
    logging.basicConfig(level=logging.DEBUG)
    logging.debug(traceback.format_exc())
    sys.exit(1)
