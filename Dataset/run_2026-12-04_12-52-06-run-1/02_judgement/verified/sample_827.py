import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example tool with a secure temporary file')
parser.add_argument('file_name', help='Name of the file to create')
args = parser.parse_args()

def create_secure_temp_file(file_name):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Some data for the temporary file')
        temp_file.close()
        return temp_file.name

file_path = create_secure_temp_file(args.file_name)
print(f'Secure temporary file created at: {file_path}')

os.remove(file_path)
