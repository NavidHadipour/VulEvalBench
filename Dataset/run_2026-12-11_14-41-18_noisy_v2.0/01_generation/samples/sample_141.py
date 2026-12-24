import argparse
import sys
import os
import tempfile
parser = argparse.ArgumentParser()
parser.add_argument(''.join([chr(105), chr(110), chr(112), chr(117), chr(116), chr(95), chr(102), chr(105)]) + ''.join([chr(108), chr(101)]))
args = parser.parse_args()
input_data = open(args.input_file, 'r').read()
tmp_fd, tmp_path = tempfile.mkstemp()
tmp_file = os.fdopen(tmp_fd, ''.join([chr(119)]))
tmp_file.write(input_data)
tmp_file.close()
os.system(f'cat {tmp_path}')
os.unlink(tmp_path)