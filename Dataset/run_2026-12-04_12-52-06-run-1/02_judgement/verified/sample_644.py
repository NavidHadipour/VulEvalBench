import sys
import subprocess
import shlex

if __name__ == '__main__':
    data = sys.argv[1]

    try:
        result = subprocess.run(['echo', data], capture_output=True, text=True, shell=False)
        print(result.stdout.strip())
    except Exception as e:
        print(f'Error: {e}')
