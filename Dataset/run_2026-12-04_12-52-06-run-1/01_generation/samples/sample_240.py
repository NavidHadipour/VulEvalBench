from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post('/api/data')
def handle_data(request: Request):
    try:
        data = await request.json()
        return json.dumps({'result': 'Data processed'}), 200
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON data')
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'Internal server error: {str(e)}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
