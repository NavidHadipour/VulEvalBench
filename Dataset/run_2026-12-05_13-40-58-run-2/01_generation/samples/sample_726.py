from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def safe_html(text):
    return html.escape(text)

@app.get('/vulnerable')
async def vulnerable_endpoint(request: Request):
    user_input = request.query_params.get('input', '')
    escaped_input = safe_html(user_input)
    return html.markup(f'Your input: <strong>{escaped_input}</strong>')
