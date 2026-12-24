from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def process_data(data: str) -> str:
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode('utf-8'))
    temp_file.close()
    return os.path.abspath(temp_file.name)

@app.post('/process')
def handle_request(request: Request) -> str:
    try:
        data = await request.json()
        result = process_data(data['input'])
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
