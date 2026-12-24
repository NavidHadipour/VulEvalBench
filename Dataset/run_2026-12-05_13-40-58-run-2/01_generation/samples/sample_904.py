from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

@app.post('/upload')
async def upload_file(request: Request):
    try:
        data = await request.form()
        file = data['file']
        uploaded_file_path = os.path.join(BASE_DIR, file.filename)
        if not os.path.abspath(uploaded_file_path).startswith(BASE_DIR):
            raise HTTPException(status_code=400, detail='Invalid file path')
        with open(uploaded_file_path, 'wb') as f:
            f.write(file.file.read())
        return {'message': 'File uploaded successfully'}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
