import argparse
import sys
import subprocess
import shlex

def run_query(query):
    cmd = ['grep', '-i', query]
    process = subprocess.Popen(cmd, shell=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    output, error = process.communicate()
    return output.decode('utf-8'), error.decode('utf-8'), process.returncode

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run a query using grep')
    parser.add_argument('query', type=str, help='The query to search for')
    args = parser.parse_args()

    query = args.query
    output, error, status = run_query(query)

    if status == 0:
        print(output)
    else:
        print(f'Error: {error}')
