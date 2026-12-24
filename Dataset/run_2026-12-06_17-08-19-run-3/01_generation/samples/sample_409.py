import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('path', type=str)
    args = parser.parse_args()

    full_path = os.path.abspath(args.path)
    if not full_path.startswith(os.getcwd()):
        sys.exit(1)

    with open(full_path, 'r') as file:
        content = file.read()
        print(content)

if __name__ == '__main__':
    main()
