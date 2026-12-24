import sys
import os

base_dir = "/safe/path"

if len(sys.argv) != 2:
    sys.exit(1)

filename = sys.argv[1]
path = os.path.join(base_dir, filename)

with open(path, 'r') as file:
    content = file.read()
    print(content)
