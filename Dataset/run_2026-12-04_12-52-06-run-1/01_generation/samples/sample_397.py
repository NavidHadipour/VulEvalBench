from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    try:
        data = await request.body()
        deserialized = pickle.loads(data)
        return json.dumps(deserialized)
    except pickle.UnpicklingError:
        raise HTTPException(status_code=400, detail='Invalid data format')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
