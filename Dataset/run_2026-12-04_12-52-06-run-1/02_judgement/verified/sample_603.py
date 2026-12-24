import sys
import os
import tempfile

def process_data(data):
    temp_file_path = os.path.join(os.getcwd(), 'temp_data.txt')
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode())
        print(f'Temporary file created at: {temp_file_path}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python script.py <data>')
        sys.exit(1)

    data = sys.argv[1]
    process_data(data)
