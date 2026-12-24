from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

operations = {
    'add': lambda x, y: x + y,
    'sub': lambda x, y: x - y,
    'mul': lambda x, y: x * y,
    'div': lambda x, y: x / y if y != 0 else None
}

@app.post('/calculate')
async def calculate(request: Request):
    data = await request.json()
    operation = data.get('operation')
    x = data.get('x')
    y = data.get('y')

    if operation not in operations or not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        raise HTTPException(status_code=400, detail='Invalid input')

    result = operations[operation](x, y)
    if result is None:
        raise HTTPException(status_code=400, detail='Division by zero')

    return {'result': result}
