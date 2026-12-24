import sys
import os
import stat

input_file = sys.argv[1]

with open(input_file, 'w') as file:
    os.chmod(file.name, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)
    file.write('Sensitive data written to file')
