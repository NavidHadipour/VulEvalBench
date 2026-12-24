import sys
import os
import stat

user_input = sys.argv[1]

if not os.path.isabs(user_input) and '..' not in user_input:
    file_path = os.path.join(os.getcwd(), user_input)
else:
    raise ValueError('Invalid path')

with open(file_path, 'w') as f:
    f.write('sensitive data')

os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
