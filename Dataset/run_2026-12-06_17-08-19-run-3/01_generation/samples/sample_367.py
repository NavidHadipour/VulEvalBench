from fastapi import FastAPI, Request, HTTPException
import os
import stat

app = FastAPI()

@app.post('/upload')
async def upload_file(request: Request):
    data = await request.json()
    file_path = data.get('file_path')

    if not file_path:
        raise HTTPException(status_code=400, detail='File path is required')

    with open(file_path, 'wb') as f:
        f.write(data.get('file_content'))

    os.chmod(file_path, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

    return {'message': 'File uploaded successfully'}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
