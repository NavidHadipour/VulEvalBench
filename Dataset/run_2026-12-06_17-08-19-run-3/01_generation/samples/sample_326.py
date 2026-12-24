from fastapi import FastAPI, Request, HTTPException
import secrets

app = FastAPI()

@app.post('/create_session/')
def create_session(request: Request):
    session_id = secrets.token_urlsafe()
    return {'session_id': session_id}
