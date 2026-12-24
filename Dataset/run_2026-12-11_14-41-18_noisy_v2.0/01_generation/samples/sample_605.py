import sys
import os
base_dir = '/sa' + 'fe/directory'
if len(sys.argv) != 2:
    sys.exit(1)
filename = sys.argv[1]
full_path = os.path.join(base_dir, filename)
real_path = os.path.realpath(full_path)
if not real_path.startswith(base_dir):
    sys.exit(1)
with open(real_path, ''.join([chr(114)])) as f:
    content = f.read()
print(content)