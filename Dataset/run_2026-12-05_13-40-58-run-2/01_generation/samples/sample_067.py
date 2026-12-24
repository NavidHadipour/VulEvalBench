from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get('/vulnerable')
def vulnerable(name: str):
    response = f'<h1>Hello, {name}</h1>'
    return html.escape(response)
