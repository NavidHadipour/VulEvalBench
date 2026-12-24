import sys
import subprocess
import shlex

if len(sys.argv) != 2:
    sys.exit(1)

filename = sys.argv[1]

try:
    with open(filename, 'r') as file:
        content = file.read()
        result = subprocess.run(['grep', 'error', filename], capture_output=True, text=True, check=True)
        print(result.stdout)
except subprocess.CalledProcessError as e:
    print(f'Error: {e}', file=sys.stderr)
except Exception as e:
    print(f'Unexpected error: {e}', file=sys.stderr)

sys.exit(0)
