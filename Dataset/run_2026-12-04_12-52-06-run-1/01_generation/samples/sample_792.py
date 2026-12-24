import argparse
import sys
import os
import stat

def main():
    parser = argparse.ArgumentParser(description='Tool to process files with specific permissions')
    parser.add_argument('file_path', type=str, help='Path to the file to be processed')
    args = parser.parse_args()

    file_path = os.path.abspath(args.file_path)
    os.chmod(file_path, 0o600)
    print(f'File {file_path} created with permissions 0o600.')

if __name__ == '__main__':
    main()
