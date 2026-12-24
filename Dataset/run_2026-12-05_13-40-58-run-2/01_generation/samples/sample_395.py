from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def user_input(request: Request):
    user_input = request.query_params.get('input', '')
    escaped_input = html.escape(user_input)
    return html.escape(escaped_input)

@app.get('/echo')
def echo(input: str = None):
    return {'message': user_input}
