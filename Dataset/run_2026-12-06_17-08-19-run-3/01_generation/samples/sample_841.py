import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_input(input_data):
    try:
        result = 10 / input_data
        return result
    except Exception as e:
        logging.error(traceback.format_exc())
        return str(e)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input', type=int)
    args = parser.parse_args()
    output = process_input(args.input)
    print(output)

if __name__ == '__main__':
    main()
