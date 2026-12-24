from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize(request: Request):
    try:
        data = await request.body()
        unpickled_data = pickle.loads(data)
        return json.dumps(unpickled_data)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data format')
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
