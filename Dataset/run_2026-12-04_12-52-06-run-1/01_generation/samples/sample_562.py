import sys
import os
import stat
def process_file(filename):
    file_dir = os.path.dirname(filename)

    priviledges = 0o600

    with open(filename, 'w') as f:
        f.write('Data to be processed')

    os.chmod(filename, priviledges)

if __name__ == '__main__':
    try:
        process_file(sys.argv[1])
    except IndexError:
        print('Usage: python script.py <filename>')
