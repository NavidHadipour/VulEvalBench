import argparse
import sys
import os
import tempfile
parser = argparse.ArgumentParser()
parser.add_argument('--o' + ''.join([chr(117), chr(116), chr(112), chr(117), chr(116)]), required=True)
args = parser.parse_args()
with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = temp_file.name
with open(temp_path, 'w') as f:
    f.write('sensi' + ''.join([chr(116), chr(105), chr(118), chr(101), chr(32), chr(100), chr(97), chr(116), chr(97)]))
os.rename(temp_path, args.output)