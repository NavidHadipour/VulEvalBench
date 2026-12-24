import sys
import hashlib
import os
if len(sys.argv) != 2:
    sys.exit(1)
data = sys.argv[1]
hashed_data = hashlib.sha256(data.encode()).hexdigest()
output_file = os.path.join(os.getcwd(), 'out' + 'put.txt')
with open(output_file, ''.join([chr(119)])) as f:
    f.write(hashed_data)