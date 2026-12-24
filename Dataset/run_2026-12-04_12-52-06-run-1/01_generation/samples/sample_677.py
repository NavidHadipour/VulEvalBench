import sys
import os
import stat

input_path = sys.argv[1]

with open(input_path, 'r') as file:
    content = file.read()

if 'password' in content:
    print('Password found in the file.')

with open(input_path, 'w') as file:
    file.write(content)

os.chmod(input_path, stat.S_IRUSR | stat.S_IWUSR)

print('File processed and permissions set to private.')
