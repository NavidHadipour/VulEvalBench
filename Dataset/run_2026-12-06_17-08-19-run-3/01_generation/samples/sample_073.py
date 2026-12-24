import argparse
import sys
import logging
import traceback

def process_input(input_data):
    try:
        result = 10 / int(input_data)
    except Exception as e:
        logging.error(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process input data")
    parser.add_argument('input', type=str, help='Input data')
    args = parser.parse_args()
    process_input(args.input)
