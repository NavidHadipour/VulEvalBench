import argparse
import sys
import html

def process_data(data):
    escaped_data = html.escape(data)
    return escaped_data

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process user input safely')
    parser.add_argument('input', type=str, help='The input data to process')
    args = parser.parse_args()

    processed_data = process_data(args.input)

    print(processed_data)
