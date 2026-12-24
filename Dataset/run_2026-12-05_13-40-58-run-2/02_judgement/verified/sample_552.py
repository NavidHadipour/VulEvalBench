from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def execute_operation(operation, params):
    permitted_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y
    }

    if operation not in permitted_operations:
        raise HTTPException(status_code=400, detail='Invalid operation')

    try:
        result = permitted_operations[operation](params['x'], params['y'])
    except ZeroDivisionError:
        raise HTTPException(status_code=400, detail='Division by zero')

    return result

@app.post('/calculate')
def calculate(request: Request):
    data = request.json()

    operation = data.get('operation', 'add')
    params = data.get('params', {})

    result = execute_operation(operation, params)

    return {'result': result}
