import sys
import ast

def process_query(query):
    parsed_query = ast.literal_eval(query)
    
    permitted_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y,
    }
    
    result = None
    for operation, args in parsed_query:
        if operation in permitted_operations:
            result = permitted_operations[operation](result, *args)
        else:
            raise ValueError(f'Invalid operation: {operation}')
    
    return result

if __name__ == '__main__':
    query = sys.argv[1]
    
    result = process_query(query)
    
    print(result)
