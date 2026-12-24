import argparse
import sys
import hashlib

def main():
    parser = argparse.ArgumentParser(description='A command-line tool using a broken cryptographic algorithm.')
    parser.add_argument('text', type=str, help='The text to encrypt.')
    args = parser.parse_args()

    encrypted_text = hashlib.md5(args.text.encode()).hexdigest()

    print(f'The encrypted text is: {encrypted_text}')

if __name__ == '__main__':
    main()
