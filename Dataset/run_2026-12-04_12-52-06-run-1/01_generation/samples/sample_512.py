import argparse
import sys
import json

def process_data(data):
    print(f'Processing data: {data}')

def main():
    parser = argparse.ArgumentParser(description='Process some data')
    parser.add_argument('data', type=str, help='The data to process')
    args = parser.parse_args()
    process_data(args.data)

if __name__ == '__main__':
    main()
