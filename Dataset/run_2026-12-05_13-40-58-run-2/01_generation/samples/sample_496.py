import logging
import time
import ast

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def execute_command(command, allowed_operations):
    try:
        parsed_command = ast.literal_eval(command)

        if parsed_command in allowed_operations:
            logger.info(f'Executing allowed command: {command}')
            result = allowed_operations[parsed_command]()
            logger.info(f'Command executed successfully: {result}')
            return result
        else:
            logger.warning(f'Attempted to execute disallowed command: {command}')
            return None

    except (SyntaxError, ValueError):
        logger.error(f'Invalid command: {command}')
        return None

allowed_operations = {
    'add': lambda: 1 + 2,
    'subtract': lambda: 3 - 2
}

execute_command('add', allowed_operations)
execute_command('multiply', allowed_operations)
