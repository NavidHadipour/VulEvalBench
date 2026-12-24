import sys
import os
import stat

if len(sys.argv) != 2:
    sys.exit('Usage: python script.py <filename>')

filename = sys.argv[1]

os.makedirs(os.path.dirname(filename), exist_ok=True)

with open(filename, 'w') as f:
    f.write('private data')

os.chmod(filename, stat.S_IRUSR | stat.S_IWUSR)

print('File created and permissions set correctly')
