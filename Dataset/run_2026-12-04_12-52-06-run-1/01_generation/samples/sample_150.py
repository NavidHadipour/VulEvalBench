import argparse
import sys
import os
import stat

def create_secure_file(file_path):
    if not file_path.startswith('/path/to/your/app'):
        raise ValueError('Invalid file path')

    try:
        with open(file_path, 'w') as file:
            file.write('Secure file content')

        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

        print(f'File created at {file_path} with correct permissions')
    except Exception as e:
        print(f'Error creating file: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a secure file')
    parser.add_argument('file_path', type=str, help='Path to the file to create')

    args = parser.parse_args()

    create_secure_file(args.file_path)
