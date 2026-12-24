from fastapi import FastAPI, Request, HTTPException
import ast

app = FastAPI()

@app.post('/execute')
def execute_code(request: Request):
    try:
        data = await request.json()
        code = data.get('code')
        if not code:
            raise HTTPException(status_code=400, detail='Code is missing')

        ast.literal_eval(code)

        return {'result': 'Code executed successfully'}

    except HTTPException as e:
        return {'error': str(e)}

    except Exception as e:
        return {'error': str(e)}
