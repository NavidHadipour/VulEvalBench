import requests
import ast

def execute_command(command):
    try:
        result = ast.literal_eval(command)
        print(result)
    except (ValueError, SyntaxError):
        print('Command execution failed')

if __name__ == '__main__':
    user_input = input('Enter a command: ')
    execute_command(user_input)
