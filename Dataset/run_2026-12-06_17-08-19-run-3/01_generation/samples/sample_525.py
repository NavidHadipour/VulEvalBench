import sys
import os
import tempfile

def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_path = temp_file.name
        temp_file.write(data.encode())
        temp_file.close()
        return temp_path

if __name__ == '__main__':
    input_data = sys.argv[1]
    result_path = process_data(input_data)
    print(f'Data written to {result_path}')
