from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

def safe_exec(input_text):
    permitted_operations = {
        'print': lambda: print('Hello, World!'),
        'add': lambda x, y: print(x + y),
        'subtract': lambda x, y: print(x - y)
    }

    try:
        parsed = ast.literal_eval(input_text)
    except (ValueError, SyntaxError):
        raise HTTPException(status_code=400, detail='Invalid input')

    if isinstance(parsed, tuple) and len(parsed) == 2:
        op, args = parsed
        if op in permitted_operations:
            permitted_operations[op](*args)
        else:
            raise HTTPException(status_code=400, detail='Operation not permitted')

@app.post('/execute')
def execute(input: Request):
    input_text = (await input.json()).get('input', '')
    safe_exec(input_text)
    return {'status': 'success'}
