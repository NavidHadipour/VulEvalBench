import sys
import os
import tempfile

def process_data(data):
    with open('output.txt', 'w') as f:
        f.write(data)

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
