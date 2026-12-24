import sys
import json

if len(sys.argv) != 2:
    sys.exit(1)

try:
    with open(sys.argv[1], 'r') as f:
        data = json.load(f)
except json.JSONDecodeError as e:
    sys.stderr.write(f'JSON decode error: {e}\n')
    sys.exit(1)

print(data)
