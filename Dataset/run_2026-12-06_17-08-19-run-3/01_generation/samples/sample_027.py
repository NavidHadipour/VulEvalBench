from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.get("/greet")
def greet(request: Request):
    name = request.query_params.get("name")
    if not name:
        raise HTTPException(status_code=400, detail="Name is required")
    response = f"Hello, {name}!"
    return response

if __name__ == "__main__":
    app.run()
