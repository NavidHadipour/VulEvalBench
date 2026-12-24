from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
async def evaluate_expression(request: Request):
    data = await request.json()
    expression = data.get('expression', '')
    try:
        result = eval(expression)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
