from flask import Response

from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def index(request: Request):
    user_input = request.query_params.get('user_input', 'Hello, World!')
    safe_input = html.escape(user_input)
    response_html = f"<h1>{safe_input}</h1>"
    return Response(response_html, media_type='text/html')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
