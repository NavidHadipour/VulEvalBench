from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.get("/greet")
def greet(request: Request):
    name = request.query_params.get("name")
    if not name:
        raise HTTPException(status_code=400, detail="Name is required")
    return f"Hello, {name}! Welcome to our website!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
