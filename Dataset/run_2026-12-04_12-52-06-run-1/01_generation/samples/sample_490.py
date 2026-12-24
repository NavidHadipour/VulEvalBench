import sys
import os

def get_env_variable(name, default=None):
    try:
        return os.getenv(name, default)
    except Exception as e:
        print(f'Error reading environment variable {name}: {e}')
        return default

password = get_env_variable('MY_PASSWORD', 'default_password')
print(f'Password: {password}')
