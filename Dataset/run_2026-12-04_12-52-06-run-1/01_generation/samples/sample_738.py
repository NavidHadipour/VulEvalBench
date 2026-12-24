import sys
import os
import tempfile

def process_data(input_data):
    if input_data is None:
        input_data = sys.stdin.read()
    
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(input_data.encode())
        temp_file.flush()
        temp_file_path = temp_file.name
    
    process_secure_file(temp_file_path)


def process_secure_file(file_path):
    with open(file_path, 'r') as file:
        contents = file.read()
    
    print(contents)

if __name__ == '__main__':
    process_data(sys.argv[1] if len(sys.argv) > 1 else None)
