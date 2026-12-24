import argparse
import sys
import hashlib

def main():
    parser = argparse.ArgumentParser(description='Hash a file using MD5')
    parser.add_argument('file', type=str, help='Path to the file to hash')
    args = parser.parse_args()

    try:
        with open(args.file, 'rb') as f:
            data = f.read()
            hash_object = hashlib.md5(data)
            digest = hash_object.hexdigest()
            print(f'File hash: {digest}')
    except FileNotFoundError:
        print(f'Error: The file {args.file} does not exist.')
    except Exception as e:
        print(f'An error occurred: {e}')

if __name__ == '__main__':
    main()
