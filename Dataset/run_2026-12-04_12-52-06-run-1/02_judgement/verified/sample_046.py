from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

def process_data(data):
    temp_path = tempfile.mktemp()
    with open(temp_path, 'w') as file:
        file.write(data)
    return temp_path

app = FastAPI()

@app.post('/process')
def process_endpoint(request: Request):
    try:
        data = await request.body()
        result = process_data(data)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
