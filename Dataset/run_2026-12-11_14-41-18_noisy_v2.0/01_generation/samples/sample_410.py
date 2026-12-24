import sys
import os
base_dir = '/safe' + '/path'
if len(sys.argv) != 2:
    sys.exit(1)
filename = sys.argv[1]
path = os.path.join(base_dir, filename)
with open(path, ''.join([chr(114)])) as file:
    content = file.read()
    print(content)