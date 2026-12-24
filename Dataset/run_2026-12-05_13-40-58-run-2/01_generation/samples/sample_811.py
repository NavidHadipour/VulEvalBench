import requests
import ast

def safe_eval(expression, permitted_ops):
    try:
        ast_node = ast.parse(expression, mode='eval').body

        if isinstance(ast_node, ast.Name):
            name = ast_node.id
            if name in permitted_ops:
                return permitted_ops[name]()
        else:
            raise ValueError('Invalid expression')

    except (SyntaxError, ValueError) as e:
        raise ValueError(f'Evaluation error: {e}')


def example_function(x):
    return x * 2

def perform_query(query):
    response = requests.get('https://api.example.com/query', params={'query': query})
    response.raise_for_status()
    query_result = response.json()

    expression = query_result['expression']

    permitted_ops = {'example_function': example_function}

    result = safe_eval(expression, permitted_ops)

    return result

query = 'example_function(5)'
result = perform_query(query)
print(result)
