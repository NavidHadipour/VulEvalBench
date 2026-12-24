from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.post('/safe-post/')
def safe_post(request: Request):
    data = await request.json()
    untrusted_text = data.get('text', '')
    safe_text = html.escape(untrusted_text)

    return {'response': f'Safe response: {safe_text}'}
