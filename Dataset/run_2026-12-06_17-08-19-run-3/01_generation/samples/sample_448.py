from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

allowed_operations = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
}

@app.post('/calculate')
async def calculate(request: Request):
    data = await request.json()
    operation = data.get('operation')
    operands = data.get('operands')

    if operation not in allowed_operations or not isinstance(operands, list) or len(operands) != 2:
        raise HTTPException(status_code=400, detail='Invalid request')

    try:
        x, y = operands
        result = allowed_operations[operation](x, y)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
