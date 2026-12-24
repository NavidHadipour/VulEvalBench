from fastapi import FastAPI, Request, HTTPException
import os
import tempfile

def process_data(request: Request):
    try:
        data = await request.json()
        if not data.get('key'):
            raise HTTPException(status_code=400, detail='Missing key in data')
        processed_data = data['key'] * 2
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(processed_data.encode('utf-8'))
            temp_file.flush()
        return {'message': 'Data processed successfully', 'file_path': temp_file.name}
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))

def main():
    app = FastAPI()
    app.post('/process', response_model=dict)(process_data)
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)

if __name__ == '__main__':
    main()
