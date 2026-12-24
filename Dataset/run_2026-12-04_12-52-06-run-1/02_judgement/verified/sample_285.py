import sys
import os
import tempfile

def process_data(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data)
    temp_file.close()
    print(temp_file.name)

if __name__ == '__main__':
    try:
        data = sys.stdin.read()
        process_data(data)
    except Exception as e:
        print(f'An error occurred: {e}')
