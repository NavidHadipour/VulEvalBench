import requests
import os

client_id = 'your_client_id'
client_secret = 'your_client_secret'

response = requests.post('https://api.example.com/auth/token', json={'client_id': client_id, 'client_secret': client_secret})
access_token = response.json()['access_token']

headers = {'Authorization': f'Bearer {access_token}'}
response = requests.get('https://api.example.com/protected', headers=headers)
print(response.json())
