from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/execute')
def execute_code(request: Request):
    input_data = await request.json()
    allowed_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
    }

    operation = input_data.get('operation', None)
    if operation is None:
        raise HTTPException(status_code=400, detail='Operation is required')

    if operation not in allowed_operations:
        raise HTTPException(status_code=400, detail='Invalid operation')

    try:
        expression = ast.parse(input_data['expression'], mode='eval').body
        result = eval(expression, allowed_operations)
    except (ast.ASTError, ZeroDivisionError) as e:
        raise HTTPException(status_code=500, detail=f'Error: {str(e)}')

    return {'result': result}
