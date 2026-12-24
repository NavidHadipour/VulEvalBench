import sys
import os
import stat

def create_private_file(filename):
    with os.fdopen(os.open(filename, os.O_CREAT | os.O_WRONLY, 0o600), 'w') as f:
        f.write('sensitive data')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python script.py <filename>')
    filename = sys.argv[1]
    create_private_file(filename)
