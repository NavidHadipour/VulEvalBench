from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/deserialize')
def deserialize_data(request: Request):
    try:
        data = await request.body()
        loaded_data = pickle.loads(data)
        return loaded_data
    except (pickle.UnpicklingError, EOFError, TypeError):
        raise HTTPException(status_code=400, detail='Invalid data format')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
