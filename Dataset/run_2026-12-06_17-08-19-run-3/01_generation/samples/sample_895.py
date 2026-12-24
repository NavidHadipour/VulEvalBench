from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

operations = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
}

@app.post('/calculate')
def calculate(request: Request):
    data = await request.json()
    if 'op' not in data or 'a' not in data or 'b' not in data:
        raise HTTPException(status_code=400, detail='Missing operation or operands')
    op = data['op']
    a = data['a']
    b = data['b']
    if op not in operations:
        raise HTTPException(status_code=400, detail='Invalid operation')
    result = operations[op](a, b)
    return {'result': result}
