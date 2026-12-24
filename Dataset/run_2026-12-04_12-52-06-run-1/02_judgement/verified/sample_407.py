import sys
import os
import stat

if len(sys.argv) != 2:
    print('Usage: python script.py <file_name>')
    sys.exit(1)

file_name = sys.argv[1]
try:
    os.chmod(file_name, 0o777)
except OSError as e:
    print(f'Error: {e}')
    sys.exit(1)

print(f'File {file_name} has been created with permissions 0777.')
