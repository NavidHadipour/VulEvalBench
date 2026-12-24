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
    operation = data.get('operation')
    args = data.get('args')

    if operation not in operations or not isinstance(args, list) or len(args) != 2:
        raise HTTPException(status_code=400, detail='Invalid request')

    try:
        x, y = map(float, args)
        result = operations[operation](x, y)
    except (ValueError, KeyError):
        raise HTTPException(status_code=400, detail='Invalid arguments')

    return {'result': result}
