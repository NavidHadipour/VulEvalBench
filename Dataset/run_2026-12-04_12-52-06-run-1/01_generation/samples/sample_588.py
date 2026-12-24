import sys
import subprocess
import shlex

def process_data(data):
    try:
        result = subprocess.run(shlex.split('echo ' + data), capture_output=True, text=True, shell=False)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f'Error: {e.stderr}'

def main():
    if len(sys.argv) > 1:
        data = sys.argv[1]
        print(process_data(data))
    else:
        print('Usage: python script.py <data>')

if __name__ == '__main__':
    main()
