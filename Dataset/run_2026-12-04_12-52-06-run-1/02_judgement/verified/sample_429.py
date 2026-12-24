from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

app = FastAPI()

def create_temp_file(data: str) -> str:
    temp_file_path = os.path.join('/tmp', 'temp_file.txt')
    with open(temp_file_path, 'w') as file:
        file.write(data)
    return temp_file_path

@app.post('/submit')
def submit(request: Request) -> str:
    try:
        data = await request.json()
        temp_file_path = create_temp_file(data)
        return f'Temporary file created at {temp_file_path}'
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
