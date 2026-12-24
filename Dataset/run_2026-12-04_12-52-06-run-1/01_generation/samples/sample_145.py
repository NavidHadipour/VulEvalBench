import argparse
import sys
import os
import stat

def create_file(file_path):
    if file_path.startswith(os.getcwd() + '/'):
        try:
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            with open(file_path, 'w') as f:
                f.write('Hello, world!')
            os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
            print(f'File {file_path} created with least-privilege permissions.')
        except Exception as e:
            print(f'Error creating file: {e}')

def main():
    parser = argparse.ArgumentParser(description='Create a file with minimal permissions.')
    parser.add_argument('file_path', help='Path to the file to create')
    args = parser.parse_args()
    create_file(args.file_path)

def run():
    main()

if __name__ == '__main__':
    run()
