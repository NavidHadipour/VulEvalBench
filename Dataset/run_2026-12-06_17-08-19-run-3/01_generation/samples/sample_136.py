from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post('/data')
async def receive_data(request: Request):
    try:
        data = await request.json()
        parsed_data = json.loads(data)
        return {'received': parsed_data}
    except ValueError as e:
        raise HTTPException(status_code=400, detail='Invalid JSON')
    except Exception as e:
        raise HTTPException(status_code=500, detail='Internal server error')
