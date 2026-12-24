import sys
import os
import stat

file_name = sys.argv[1]

file_mode = 0o600

with os.open(file_name, os.O_WRONLY | os.O_CREAT, file_mode) as file:
    file.write(b'Sensitive data')

print(f'File {file_name} created with least-privilege permissions.')
