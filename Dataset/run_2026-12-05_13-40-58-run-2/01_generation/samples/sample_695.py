from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
def eval_expression(request: Request):
    try:
        expression = await request.json()
        ast.literal_eval(expression)
        return {'result': 'Expression evaluated successfully'}
    except Exception as e:
        return HTTPException(status_code=400, detail=str(e))

@app.post('/exec')
def exec_code(request: Request):
    try:
        code = await request.json()
        exec(code)
        return {'result': 'Code executed successfully'}
    except Exception as e:
        return HTTPException(status_code=400, detail=str(e))

@app.post('/compile')
def compile_code(request: Request):
    try:
        code = await request.json()
        ast.parse(code)
        return {'result': 'Code compiled successfully'}
    except Exception as e:
        return HTTPException(status_code=400, detail=str(e))
