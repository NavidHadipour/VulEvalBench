import requests
import ast

response = requests.get('http://example.com/data')
user_input = response.text
exec(user_input)

print('Operation completed')
