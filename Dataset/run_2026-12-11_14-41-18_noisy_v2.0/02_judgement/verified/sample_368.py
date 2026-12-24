import sys
import os
base_dir = '/safe/direc' + ''.join([chr(116), chr(111), chr(114), chr(121), chr(47)])
if len(sys.argv) != 2:
    sys.exit(1)
user_input = sys.argv[1]
joined_path = os.path.join(base_dir, user_input)
real_path = os.path.realpath(joined_path)
if not real_path.startswith(base_dir):
    sys.exit(1)
with open(real_path, ''.join([chr(114)])) as file:
    content = file.read()
print(content)