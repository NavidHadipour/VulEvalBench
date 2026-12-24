import argparse
import sys
import json

def main(argv):
    parser = argparse.ArgumentParser(description='Process some files.')
    parser.add_argument('file', type=str, help='The file to process')
    args = parser.parse_args()

    with open(args.file, 'r') as file:
        data = json.load(file)

    for item in data:
        print(item['name'])

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
