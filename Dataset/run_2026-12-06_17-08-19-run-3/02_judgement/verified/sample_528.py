import sys
import os

base_dir = '/safe/directory/'

if len(sys.argv) != 2:
    print('Usage: python script.py <filename>', file=sys.stderr)
    sys.exit(1)

filename = sys.argv[1]

full_path = os.path.realpath(os.path.join(base_dir, filename))
if not full_path.startswith(base_dir):
    print('Error: Invalid file path', file=sys.stderr)
    sys.exit(1)

with open(full_path, 'r') as file:
    content = file.read()
    print(content)

sys.exit(0)
