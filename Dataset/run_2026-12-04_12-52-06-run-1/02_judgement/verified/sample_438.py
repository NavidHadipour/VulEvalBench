import sys
import os
import stat

def process_data(data):
    file_path = '/path/to/data.txt'
    file_mode = 0o600

    with open(file_path, 'w') as f:
        f.write(data)

    os.chmod(file_path, file_mode)

    print(f'File {file_path} created with permissions {oct(file_mode)}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
