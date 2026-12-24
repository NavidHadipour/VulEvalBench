import argparse
import sys
import os
import tempfile


parser = argparse.ArgumentParser()
parser.add_argument('--output', required=True)
args = parser.parse_args()


with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = temp_file.name

with open(temp_path, 'w') as f:
    f.write('sensitive data')

os.rename(temp_path, args.output)
