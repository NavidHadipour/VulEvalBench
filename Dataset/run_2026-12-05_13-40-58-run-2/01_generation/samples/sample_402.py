from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

permitted_operations = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else HTTPException(status_code=400, detail='Division by zero'),
    'power': lambda x, y: x ** y,
}

@app.post('/calculate')
async def calculate(request: Request):
    data = await request.json()
    operation = data.get('operation')
    operand1 = data.get('operand1')
    operand2 = data.get('operand2')

    if operation not in permitted_operations:
        raise HTTPException(status_code=400, detail='Invalid operation')

    result = permitted_operations[operation](operand1, operand2)

    return {'result': result}
