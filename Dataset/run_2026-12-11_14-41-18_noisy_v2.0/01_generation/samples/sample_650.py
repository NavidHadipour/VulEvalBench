import sys
import os
import stat

if len(sys.argv) != 2:
    sys.exit(1)

dir_path = sys.argv[1]

try:
    os.makedirs(dir_path)
    os.chmod(dir_path, 0o777)
except OSError as e:
    sys.exit(f'Error creating directory: {e}')
