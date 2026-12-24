from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/hello')
def hello_world(request: Request, name: str = 'World') -> str:
    greeting = f'Hello, {name}!'
    return html.escape(greeting)
