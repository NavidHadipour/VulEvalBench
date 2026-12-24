from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get("/greet")
async def greet(request: Request, name: str):
    if not name.isalpha():
        raise HTTPException(status_code=400, detail="Invalid name")
    safe_name = html.escape(name)
    return {'message': f'Hello, {safe_name}!'}
