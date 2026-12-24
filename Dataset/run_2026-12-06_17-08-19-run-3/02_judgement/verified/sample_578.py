from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get("/data")
def get_data(request: Request):
    try:
        user_id = request.headers.get("X-User-ID")
        if not user_id:
            raise HTTPException(status_code=400, detail="User ID required")
        data = fetch_data(user_id)
        return data
    except Exception as e:
        logging.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=str(e))

async def fetch_data(user_id: str):
    return {"user_id": user_id, "data": "sensitive information"}
