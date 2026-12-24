import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('input_file')
args = parser.parse_args()

input_data = open(args.input_file, 'r').read()
tmp_fd, tmp_path = tempfile.mkstemp()
tmp_file = os.fdopen(tmp_fd, 'w')
tmp_file.write(input_data)
tmp_file.close()

os.system(f'cat {tmp_path}')

os.unlink(tmp_path)
