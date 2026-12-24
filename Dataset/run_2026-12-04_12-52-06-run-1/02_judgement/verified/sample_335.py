import sys
import subprocess
import shlex

def process_data(data):
    print('Processing data:', data)

if __name__ == '__main__':
    untrusted_input = sys.argv[1]
    process_data(untrusted_input)
