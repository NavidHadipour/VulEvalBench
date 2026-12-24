import sys
import os


def get_secure_environment_variable(variable_name):
    if variable_name in os.environ:
        return os.environ[variable_name]
    else:
        raise ValueError(f'Environment variable {variable_name} not found')

try:
    password = get_secure_environment_variable('MY_PASSWORD')
    print(f'Password: {password}')
except ValueError as e:
    print(f'Error: {e}')
