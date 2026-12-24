import argparse
import sys
import os
import tempfile

def process_data(data):
    with open('input.txt', 'w') as file:
        file.write(data)

def main(argv):
    parser = argparse.ArgumentParser(description='Process data securely.')
    parser.add_argument('data', type=str, help='Data to process.')
    args = parser.parse_args()

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        process_data(args.data)

    print(f'Processed data stored in {temp_file.name}')

if __name__ == '__main__':
    main(sys.argv[1:])
