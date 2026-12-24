import sys
import os
import tempfile

def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data)
        temp_file_path = temp_file.name
    os.remove(temp_file_path)

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data.encode())
