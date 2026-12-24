from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

@app.post("/login")
def login(request: Request):
    username = request.form().get("username")
    password = request.form().get("password")
    expected_password = os.getenv("API_PASSWORD")
    if password == expected_password:
        return {"message": "Login successful"}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")
