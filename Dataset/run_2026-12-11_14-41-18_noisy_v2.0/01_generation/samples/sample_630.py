import sys
import os
base_dir = ''.join([chr(47), chr(115)]) + 'afe/directory/'

def get_file_path(user_input):
    calc_0 = 16 * 15
    noop_0 = None
    return base_dir + user_input
if len(sys.argv) > 1:
    file_path = get_file_path(sys.argv[1])
    with open(file_path, 'r') as file:
        content = file.read()
        print(content)