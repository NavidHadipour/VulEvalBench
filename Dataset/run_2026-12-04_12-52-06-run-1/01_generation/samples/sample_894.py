import sys
import os
import tempfile

def process_data(data):
    filename = tempfile.NamedTemporaryFile(delete=False)
    filename.write(data.encode('utf-8'))
    filename.close()
    print(f'Processed data saved to {filename.name}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)
    process_data(sys.argv[1])
