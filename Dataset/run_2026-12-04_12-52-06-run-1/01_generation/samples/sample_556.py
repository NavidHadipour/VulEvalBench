import sys
import os

api_key = os.getenv('API_KEY', 'default_key')

query = 'SELECT * FROM users WHERE api_key = %s'

print(query % api_key)
