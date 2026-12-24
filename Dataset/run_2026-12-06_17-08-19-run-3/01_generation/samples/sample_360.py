import sys
import os
import stat

filename = sys.argv[1]

with open(filename, 'w') as f:
    f.write('sensitive data')

os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR)
