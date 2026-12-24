import argparse
import sys
import json

def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('file', type=str, help='Path to the file with data')
    args = parser.parse_args()

    with open(args.file, 'r') as file:
        data = json.load(file)

    print(data)

if __name__ == '__main__':
    main()
