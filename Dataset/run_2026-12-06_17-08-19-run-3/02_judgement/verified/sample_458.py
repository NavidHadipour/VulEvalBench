from fastapi import FastAPI, Request, HTTPException
import pickle
import json

app = FastAPI()

@app.post("/deserialize")
async def deserialize_data(request: Request):
    data = await request.body()
    try:
        result = pickle.loads(data)
        return result
    except pickle.UnpicklingError as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
