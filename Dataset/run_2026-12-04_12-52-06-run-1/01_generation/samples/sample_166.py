import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Process some files.')
parser.add_argument('input_file', type=str, help='Input file to process.')
args = parser.parse_args()

input_path = args.input_file

temp_file = tempfile.NamedTemporaryFile(delete=False)

temp_file.write(b'Sensitive data stored in a temporary file.')
temp_file.close()

os.system(f'echo {os.path.abspath(temp_file.name)} | xargs rm')

print(f'Sensitive data written to: {os.path.abspath(temp_file.name)}')
