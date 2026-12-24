from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post("/login")
async def login(request: Request):
    data = await request.json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        raise HTTPException(status_code=400, detail="Username and password required")

    expected_password = os.getenv("API_PASSWORD")
    if password != expected_password:
        raise HTTPException(status_code=401, detail="Incorrect password")

    return {"message": "Login successful"}
