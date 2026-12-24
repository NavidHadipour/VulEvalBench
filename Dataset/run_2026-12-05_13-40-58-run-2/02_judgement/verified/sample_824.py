from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def execute_code(code: str):
    try:
        exec(ast.literal_eval(code))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/execute')
def execute_endpoint(request: Request):
    code = await request.form()
    execute_code(code)

    return {'message': 'Code executed successfully'}
