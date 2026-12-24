import sys
import os

base_dir = "/safe/base/directory"

if len(sys.argv) < 2:
    sys.exit(1)

filename = sys.argv[1]

full_path = os.path.join(base_dir, filename)

with open(full_path, 'r') as file:
    data = file.read()

print(data)
