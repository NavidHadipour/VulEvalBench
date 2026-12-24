from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post("/data")
def receive_data(request: Request):
    data = await request.json()
    try:
        parsed_data = json.load(data)
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid JSON")

    return {"received": parsed_data}
