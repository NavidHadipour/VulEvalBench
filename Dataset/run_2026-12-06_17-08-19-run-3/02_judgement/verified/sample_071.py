import sys
import os
import tempfile

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = temp_file.name
    print(f'Temporary file created at: {temp_path}')

with open(temp_path, 'w') as f:
    f.write('Sample data')

os.unlink(temp_path)
print('Temporary file deleted')

sys.exit(0)
