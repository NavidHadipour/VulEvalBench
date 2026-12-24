import sys
import os

base_dir = "/safe/directory/"

def get_file_path(user_input):
    return base_dir + user_input

if len(sys.argv) > 1:
    file_path = get_file_path(sys.argv[1])
    with open(file_path, 'r') as file:
        content = file.read()
        print(content)
