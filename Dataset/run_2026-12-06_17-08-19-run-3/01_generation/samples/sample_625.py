import argparse
import sys
import logging
import traceback

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file', type=str)
    args = parser.parse_args()

    try:
        with open(args.file, 'r') as f:
            content = f.read()
    except Exception as e:
        logging.error('Error reading file: %s', e)
        print(traceback.format_exc())
        sys.exit(1)

    print(content)

if __name__ == '__main__':
    main()
