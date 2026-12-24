import requests
import os

def query_external_service(base_dir, query):
    full_path = os.path.join(base_dir, query)
    real_path = os.path.realpath(full_path)
    if real_path.startswith(base_dir):
        response = requests.get(real_path)
        return response
    else:
        return 'Path is outside the base directory'

base_directory = '/path/to/base'
query_string = 'user_data.txt'
result = query_external_service(base_directory, query_string)
print(result)
