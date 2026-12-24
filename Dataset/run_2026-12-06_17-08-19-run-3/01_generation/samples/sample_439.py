from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
async def evaluate(request: Request):
    data = await request.json()
    try:
        code = data['code']
        result = eval(code)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
