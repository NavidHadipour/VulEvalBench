from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/xss')
def xss_endpoint(request: Request):
    user_input = request.query_params.get('input', '')

    safe_input = html.escape(user_input)

    response_content = f'<html><body><h1>{safe_input}</h1></body></html>'

    return response_content
