from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get("/")
def home(request: Request):
    user_input = request.query_params.get("input", "default_value")
    return html.escape(user_input) + """<script>alert('XSS')</script>"""
