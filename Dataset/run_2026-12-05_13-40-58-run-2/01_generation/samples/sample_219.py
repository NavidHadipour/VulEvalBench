import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Query a database with a filename')
    parser.add_argument('filename', type=str, help='Database filename')
    args = parser.parse_args()

    base_dir = '/path/to/base/directory'
    full_path = os.path.join(base_dir, args.filename)

    if not os.path.commonprefix([base_dir, full_path]) == base_dir:
        print('Access denied')
        sys.exit(1)

    print('Querying database:', full_path)

if __name__ == '__main__':
    main()
