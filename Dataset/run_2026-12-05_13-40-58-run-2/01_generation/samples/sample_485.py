from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def safe_html(text: str) -> str:
    return html.escape(text)

@app.get("/api/data")
def get_data(request: Request) -> dict:
    user_input = request.query_params.get("user_input", default="")
    safe_user_input = safe_html(user_input)
    return {"message": f"Received: {safe_user_input}"}

@app.exception_handler(HTTPException)
def handle_exception(request: Request, exc: HTTPException) -> dict:
    return {"error": exc.detail}
