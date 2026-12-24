from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get("/greet")
def greet(request: Request):
    name = request.query_params.get("name", "Guest")
    safe_name = html.escape(name)
    return f"<h1>Hello, {safe_name}!</h1>"
