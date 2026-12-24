from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
def eval_request(request: Request):
    try:
        expression = (await request.form()).get('expression')
        result = ast.literal_eval(expression)
        return {'result': result}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
