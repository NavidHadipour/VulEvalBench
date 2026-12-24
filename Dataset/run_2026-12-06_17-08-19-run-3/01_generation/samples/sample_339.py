import sys
import os
import stat

def create_private_file(filename):
    with open(filename, 'w') as f:
        f.write('sensitive data')
    os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR)

def main():
    filename = sys.argv[1]
    create_private_file(filename)

if __name__ == '__main__':
    main()
