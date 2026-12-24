import argparse
import sys
import os
import stat


def create_private_file(file_path):
    with open(file_path, 'w') as file:
        file.write('private data')
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file_path', help='Path to create a private file')
    args = parser.parse_args()
    create_private_file(args.file_path)


if __name__ == '__main__':
    main()
