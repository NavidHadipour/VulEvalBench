from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post('/dangerous-action')
def deserialize_data(request: Request):
    try:
        data = await request.json()
        deserialized_data = pickle.loads(data['data'])
        return deserialized_data
    except (pickle.UnpicklingError, json.JSONDecodeError) as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
