import sys
import os
import stat

def process_file(filename):
    if not os.path.isfile(filename):
        print(f'Error: {filename} is not a file.')
        sys.exit(1)

    file_stat = os.stat(filename)
    if not (file_stat.st_mode & stat.S_IWOTH):
        print(f'Error: {filename} does not have write permissions for others.')
        sys.exit(1)

    with open(filename, 'r') as file:
        content = file.read()

    with open(filename, 'w') as file:
        file.write(content)

    print(f'File {filename} processed successfully.')

if __name__ == '__main__':
    filename = sys.argv[1]
    process_file(filename)
