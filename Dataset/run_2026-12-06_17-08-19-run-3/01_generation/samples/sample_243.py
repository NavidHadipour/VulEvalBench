import sys
import os
import tempfile

def process_data(input_data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(input_data.encode())
        temp_file_path = temp_file.name
        os.system(f'command_to_process {temp_file_path}')
        os.unlink(temp_file_path)

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_data(input_data)
