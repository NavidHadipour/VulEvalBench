from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.post('/login')
def login(request: Request):
    username = await request.json().get('username')
    password = await request.json().get('password')

    if not username or not password:
        raise HTTPException(status_code=400, detail='Username and password are required')

    untrusted_input = f'You are logged in as {username}.'

    escaped_input = html.escape(untrusted_input)

    return {'message': escaped_input}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
