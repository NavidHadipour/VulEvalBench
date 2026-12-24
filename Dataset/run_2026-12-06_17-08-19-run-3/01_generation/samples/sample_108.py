from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post("/data")
async def receive_data(request: Request):
    try:
        data = await request.json()
        parsed_data = json.loads(json.dumps(data))
        return {"message": "Data received", "data": parsed_data}
    except json.JSONDecodeError as e:
        raise HTTPException(status_code=400, detail=str(e))
