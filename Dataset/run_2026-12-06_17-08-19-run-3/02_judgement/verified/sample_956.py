from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
async def eval_expr(request: Request):
    data = await request.json()
    expr = data.get('expr', '')
    return {'result': eval(expr)}
