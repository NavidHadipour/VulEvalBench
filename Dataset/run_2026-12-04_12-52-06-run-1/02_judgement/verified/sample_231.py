import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Create a secure temporary file.')
parser.add_argument('filename', type=str, help='The name of the file to create.')
args = parser.parse_args()

def create_secure_temp_file(filename):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'Secure content')
        temp_file.flush()
        os.chmod(temp_file.name, 0o600)

    return temp_file.name

if __name__ == '__main__':
    try:
        filename = args.filename
        secure_filename = create_secure_temp_file(filename)
        print(f'Secure temporary file created: {secure_filename}')
    except Exception as e:
        print(f'Error creating secure temporary file: {e}')
