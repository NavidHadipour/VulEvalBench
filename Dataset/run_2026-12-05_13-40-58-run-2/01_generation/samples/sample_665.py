import requests
import ast

def execute_command(command):
    safe_operations = {
        'print': lambda x: print(x),
        'sum': lambda x: sum(x),
        'len': lambda x: len(x)
    }

    parsed_command = ast.literal_eval(command)
    if parsed_command in safe_operations:
        safe_operations[parsed_command]()
    else:
        raise ValueError('Command not allowed')

command = input('Enter a command: ')
try:
    execute_command(command)
except ValueError as e:
    print(e)
