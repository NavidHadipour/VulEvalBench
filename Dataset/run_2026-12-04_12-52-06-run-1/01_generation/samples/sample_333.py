import requests
import os
import stat

def get_file(file_path):
    file_handle = os.open(file_path, os.O_CREAT | os.O_WRONLY, stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH)
    os.write(file_handle, b'Initial content')
    os.close(file_handle)
    return file_path

if __name__ == '__main__':
    file_path = '/path/to/file'
    get_file(file_path)
