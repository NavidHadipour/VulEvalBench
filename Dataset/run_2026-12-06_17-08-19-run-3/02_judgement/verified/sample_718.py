from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
async def eval_code(request: Request):
    data = await request.json()
    try:
        user_input = data['code']
        exec(user_input)
        return {'result': 'Code executed successfully'}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
