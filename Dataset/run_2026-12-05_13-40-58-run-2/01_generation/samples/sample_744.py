from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
def eval_expression(request: Request):
    data = await request.json()
    expression = data.get('expression')
    if expression:
        try:
            result = ast.literal_eval(expression)
            return {'result': result}
        except (ValueError, SyntaxError):
            return HTTPException(status_code=400, detail='Invalid expression')
    return HTTPException(status_code=400, detail='No expression provided')
