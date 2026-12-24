from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
import html

app = FastAPI()

@app.get('/greet')
def greet(name: str):
    return HTMLResponse(f'Hello, {name}!')
