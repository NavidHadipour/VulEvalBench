from flask import Response

from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/safe-response')
def safe_response(request: Request, input_text: str):
    untrusted_input = input_text
    
    safe_output = html.escape(untrusted_input)
    
    response_html = f'<html><body><h1>Hello, {safe_output}!</h1></body></html>'
    
    return Response(response_html, media_type='text/html')
