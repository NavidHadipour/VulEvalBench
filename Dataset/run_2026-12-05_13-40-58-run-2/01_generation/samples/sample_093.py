from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

permitted_operations = {
    'print': print,
    'sum': sum,
    'len': len,
    'type': type
}

@app.post('/execute')
async def execute(request: Request):
    data = await request.json()
    operation = data.get('operation')
    args = data.get('args', [])

    if operation not in permitted_operations:
        raise HTTPException(status_code=400, detail='Invalid operation')

    try:
        result = permitted_operations[operation](*args)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    return {'result': result}

@app.get('/example')
async def example(request: Request):
    return {'example': 'This is an example endpoint'}

@app.get('/about')
async def about(request: Request):
    return {'about': 'This is an about endpoint'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
