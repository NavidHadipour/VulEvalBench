import sys
import os
import stat

input_file = sys.argv[1]

with open(input_file, 'w') as file:
    file.write('This is a test file.')
    os.chmod(input_file, 0o600)

print(f'File created: {input_file}')
