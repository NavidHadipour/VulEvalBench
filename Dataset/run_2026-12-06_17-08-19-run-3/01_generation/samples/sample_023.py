import sys
import os

base_dir = '/safe/directory'

if len(sys.argv) < 2:
    print('Usage: python script.py <filename>')
    sys.exit(1)

filename = sys.argv[1]
full_path = os.path.join(base_dir, filename)
real_path = os.path.realpath(full_path)

if not real_path.startswith(base_dir):
    print('Error: Path traversal detected')
    sys.exit(1)

with open(real_path, 'r') as file:
    content = file.read()
    print(content)
