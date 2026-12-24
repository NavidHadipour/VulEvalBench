from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.get("/api/data")
def get_data(url: str):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    return response.json()

if __name__ == "__main__":
    app.run()
