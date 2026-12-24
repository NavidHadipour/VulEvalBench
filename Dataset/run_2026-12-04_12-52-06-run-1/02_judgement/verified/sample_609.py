from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/secure-endpoint')
async def secure_endpoint(request: Request):
    url = 'https://example.com/api/resource'
    headers = request.headers
    data = request.json()

    context = ssl._create_unverified_context()

    try:
        response = requests.post(url, headers=headers, json=data, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

    return response.json()

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
