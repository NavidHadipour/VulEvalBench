import secrets

from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.post("/login")
def login(request: Request):
    data = request.json()
    username = data.get("username")
    password = data.get("password")

    if username == "admin" and password == "admin123":
        token = secrets.token_hex(16)
        return {"token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")
