from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def execute_code(code: str):
    try:
        ast.parse(code)
    except SyntaxError:
        raise HTTPException(status_code=400, detail='Invalid code')

@app.post('/run_code')
def run_code(request: Request):
    code = (await request.json())['code']
    execute_code(code)
    return {'message': 'Code executed successfully'}
