from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post("/login")
def login(request: Request):
    credentials = request.json()
    username = credentials.get("username")
    password = credentials.get("password")

    if username != os.getenv("API_USERNAME") or password != os.getenv("API_PASSWORD"):
        raise HTTPException(status_code=401, detail="Incorrect username or password")

    return {"message": "Login successful"}
