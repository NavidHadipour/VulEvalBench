import sys
import os
import tempfile


def process_data(data):
    query = sys.argv[1]
    filepath = os.path.join('data', query)

    with tempfile.NamedTemporaryFile(dir='data', delete=False) as temp_file:
        temp_file.write(data.encode('utf-8'))

    print(f'File created at: {temp_file.name}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <query>')
        sys.exit(1)

    data = sys.stdin.read()
    process_data(data)
