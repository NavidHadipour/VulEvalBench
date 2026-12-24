import sys
import os
import tempfile

def process_data(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode('utf-8'))
    temp_file.flush()
    temp_file_path = temp_file.name
    temp_file.close()
    print(f'Temporary file created: {temp_file_path}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
