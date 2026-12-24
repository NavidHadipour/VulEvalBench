import requests
import os

base_dir = '/var/www/myapp'

endpoint = '/api/data'
params = {
  'id': 'user123'
}

response = requests.get(f'{base_dir}{endpoint}', params=params)

if response.status_code == 200:
  data = response.json()
  print(data)
else:
  print(f'Failed to retrieve data: {response.status_code}')

path_to_file = os.path.join(base_dir, endpoint)
if os.path.realpath(path_to_file) == path_to_file and path_to_file.startswith(base_dir):
  print(f'File exists and is within base directory: {path_to_file}')
else:
  print('File does not exist or is outside base directory')
