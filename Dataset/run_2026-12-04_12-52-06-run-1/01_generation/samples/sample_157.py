from fastapi import FastAPI, Request, HTTPException
import hashlib

app = FastAPI()

def vulnerable_md5(data: str):
    return hashlib.md5(data.encode()).hexdigest()

@app.post('/api/vulnerable')
def process_data(request: Request):
    try:
        data = request.json().get('data')
        if not data:
            raise HTTPException(status_code=400, detail='Data is missing')

        result = vulnerable_md5(data)

        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
