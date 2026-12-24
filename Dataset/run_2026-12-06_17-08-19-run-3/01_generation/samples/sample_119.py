from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/eval')
def evaluate_code(code: str):
    try:
        result = eval(code)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/exec')
def execute_code(code: str):
    try:
        exec(code)
        return {'status': 'executed'}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/compile')
def compile_code(code: str):
    try:
        ast.parse(code)
        return {'status': 'compiled'}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
