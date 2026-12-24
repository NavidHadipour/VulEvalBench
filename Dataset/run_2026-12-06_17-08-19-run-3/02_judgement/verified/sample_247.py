import sys
import os

base_dir = "/safe/directory/"

if len(sys.argv) != 2:
    sys.exit(1)

filename = sys.argv[1]
path = os.path.join(base_dir, filename)

with open(path, 'r') as f:
    content = f.read()
    print(content)
