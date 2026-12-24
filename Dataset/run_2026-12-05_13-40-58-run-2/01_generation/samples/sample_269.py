from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/xss')
async def xss(request: Request):
    user_input = request.query_params.get('input', '')
    sanitized_input = html.escape(user_input)
    html_response = f'<h1>User Input: {sanitized_input}</h1>'
    return html_response
