import logging
import time
import ast

logger = logging.getLogger(__name__)

PERMITTED_OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

def safe_eval(expression):
    parsed_expression = ast.parse(expression, mode='eval')

    for node in ast.walk(parsed_expression):
        if isinstance(node, ast.BinOp):
            if not isinstance(node.left, (ast.Num, ast.Name)) or not isinstance(node.right, (ast.Num, ast.Name)):
                raise ValueError('Invalid expression: unsupported operations or data types')
        elif isinstance(node, ast.Num):
            continue
        elif isinstance(node, ast.Name):
            continue
        else:
            raise ValueError('Invalid expression: unsupported operations or data types')

    try:
        return eval(compile(parsed_expression, filename='<ast>', mode='eval'), {'__builtins__': None}, PERMITTED_OPERATIONS)
    except Exception as e:
        logger.error(f'Evaluation error: {e}')
        return 'Error: Evaluation failed'

def background_worker(task_queue):
    while True:
        task = task_queue.get()
        expression = task.get('expression', '')
        try:
            result = safe_eval(expression)
            logger.info(f'Result: {result}')
        except Exception as e:
            logger.error(f'Processing error: {e}')
        task_queue.task_done()

if __name__ == '__main__':
    import queue
    task_queue = queue.Queue()
    task_queue.put({'expression': 'add(5, 3)'})
    task_queue.put({'expression': 'multiply(4, 2)'})
    background_worker(task_queue)
    task_queue.join()
