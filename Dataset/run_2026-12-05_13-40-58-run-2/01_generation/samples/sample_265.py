from fastapi import FastAPI, Request, HTTPException
import ast
from typing import Union

app = FastAPI()

allowed_operations = {
    'print': print,
    'sum': sum,
    'len': len,
    'min': min,
    'max': max,
    'sorted': sorted,
}

@app.post('/execute')
async def execute(request: Request):
    data = await request.json()

    try:
        operation = ast.literal_eval(data.get('operation'))
        if operation not in allowed_operations:
            raise HTTPException(status_code=400, detail='Invalid operation')

        result = allowed_operations[operation](data.get('args'))

        return {'result': result}

    except (ast.literal_eval.EvalError, KeyError, TypeError) as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='127.0.0.1', port=8000)
