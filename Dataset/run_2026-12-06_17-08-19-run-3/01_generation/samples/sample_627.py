from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

@app.get("/greet")
async def greet(request: Request):
    name = request.query_params.get("name", "Guest")
    safe_name = html.escape(name)
    return {'greeting': f'Hello, {safe_name}!'}

if __name__ == '__main__':
    app.run()
