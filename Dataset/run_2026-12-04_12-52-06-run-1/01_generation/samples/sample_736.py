import sys
import os
import stat

def process_file(filename):
    with open(filename, 'wb') as f:
        f.write(b'Critical data')

if __name__ == '__main__':
    untrusted_filename = sys.argv[1]
    process_file(untrusted_filename)
