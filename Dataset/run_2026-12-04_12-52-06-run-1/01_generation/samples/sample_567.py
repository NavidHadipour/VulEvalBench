import sys
import os
import stat

def process_file(file_path):
    if not file_path.startswith('/path/to/expected/directory/'):
        raise ValueError('Invalid file path')

    with open(file_path, 'w', mode=stat.S_IRUSR | stat.S_IWUSR) as file:
        file.write('This is a private file')

if __name__ == '__main__':
    try:
        process_file(sys.argv[1])
    except ValueError as e:
        print(e)
