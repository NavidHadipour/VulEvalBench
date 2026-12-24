from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def get_user_input(request: Request):
    user_input = request.query_params.get('input', '')
    return user_input

@app.get('/greet')
async def greet(request: Request):
    user_input = get_user_input(request)
    safe_input = html.escape(user_input)
    response = f'<html><body><h1>Hello, {safe_input}!</h1></body></html>'
    return response

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
