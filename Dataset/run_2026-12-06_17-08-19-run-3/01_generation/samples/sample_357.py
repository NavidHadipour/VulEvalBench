import sys
import os
import stat

filename = sys.argv[1]

with open(filename, 'w') as f:
    f.write('data')

os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR)

with open(filename, 'r') as f:
    data = f.read()

print(data)

os.remove(filename)
