from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.post('/execute')
async def execute(request: Request):
    untrusted_input = await request.json()

    escaped_input = html.escape(untrusted_input)

    html_response = f'<h1>Result: {escaped_input}</h1>'

    return html_response
