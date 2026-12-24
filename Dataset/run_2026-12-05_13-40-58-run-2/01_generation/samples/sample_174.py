from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/execute')
def execute(request: Request):
    input_data = (await request.json())['data']

    try:
        result = ast.literal_eval(input_data)
        return {'result': result}
    except (ValueError, SyntaxError):
        raise HTTPException(status_code=400, detail='Invalid input')

@app.get('/eval')
def eval_expression(expression: str):
    try:
        result = ast.literal_eval(expression)
        return {'result': result}
    except (ValueError, SyntaxError):
        raise HTTPException(status_code=400, detail='Invalid expression')

@app.post('/exec')
def exec_command(command: str):
    try:
        result = ast.literal_eval(command)
        return {'result': result}
    except (ValueError, SyntaxError):
        raise HTTPException(status_code=400, detail='Invalid command')
