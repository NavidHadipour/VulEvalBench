from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

operations = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
}

@app.post('/calculate')
async def calculate(request: Request):
    data = await request.json()
    if 'operation' not in data or 'args' not in data:
        raise HTTPException(status_code=400, detail='Invalid request')
    operation = data['operation']
    args = data['args']

    if operation not in operations:
        raise HTTPException(status_code=400, detail='Invalid operation')

    if not isinstance(args, list) or len(args) != 2:
        raise HTTPException(status_code=400, detail='Invalid arguments')

    try:
        result = operations[operation](*args)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'result': result}
