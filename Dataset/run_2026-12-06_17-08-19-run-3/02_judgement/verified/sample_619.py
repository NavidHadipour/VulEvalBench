import sys
import os

base_dir = '/safe/base'

def process_file(file_path):
    full_path = os.path.join(base_dir, file_path)
    with open(full_path, 'r') as file:
        data = file.read()
        print(data)

if __name__ == '__main__':
    user_input = sys.argv[1]
    process_file(user_input)
