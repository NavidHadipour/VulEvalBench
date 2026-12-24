import sys
import hashlib

if len(sys.argv) != 2:
    print('Usage: python script.py <string>')
    sys.exit(1)

input_string = sys.argv[1]

hashed_string = hashlib.sha256(input_string.encode('utf-8')).hexdigest()

print(f'SHA-256 hash of the input string: {hashed_string}')
