import sys
import os

base_dir = "/safe/directory/"

if len(sys.argv) != 2:
    sys.exit(1)

user_input = sys.argv[1]

joined_path = os.path.join(base_dir, user_input)
real_path = os.path.realpath(joined_path)

if not real_path.startswith(base_dir):
    sys.exit(1)

with open(real_path, 'r') as file:
    content = file.read()

print(content)
