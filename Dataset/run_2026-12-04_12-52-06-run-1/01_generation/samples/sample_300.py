import sys
import os
import tempfile

def process_data(data):
    temp_file, temp_file_path = tempfile.mkstemp()
    try:
        with os.fdopen(temp_file, 'w') as f:
            f.write(data)
    finally:
        os.close(temp_file)

if __name__ == '__main__':
    input_data = sys.stdin.read()
    process_data(input_data)
