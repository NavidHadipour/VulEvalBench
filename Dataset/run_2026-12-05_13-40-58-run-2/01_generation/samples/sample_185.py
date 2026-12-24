import requests
import ast

def execute_safe_command(command, context):
    allowed_commands = {
        'add': lambda a, b: a + b,
        'subtract': lambda a, b: a - b,
        'multiply': lambda a, b: a * b,
        'divide': lambda a, b: a / b if b != 0 else 'Error: Division by zero'
    }

    try:
        parsed_command = ast.literal_eval(command)
        if isinstance(parsed_command, list) and len(parsed_command) == 2:
            command_name, arguments = parsed_command
            if command_name in allowed_commands:
                return allowed_commands[command_name](*arguments)
            else:
                return 'Error: Invalid command'
        else:
            return 'Error: Invalid command format'
    except (ValueError, TypeError):
        return 'Error: Command syntax error'

result = execute_safe_command('["add", [2, 3]]', {})
print(result)
