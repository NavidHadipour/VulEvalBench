from fastapi import FastAPI, Request, HTTPException
import requests
from urllib.parse import urlparse

app = FastAPI()

allow_list = ['https://example.com']

@app.post('/submit')
async def submit(request: Request):
    data = await request.json()
    url = data.get('url')
    if url:
        parsed_url = urlparse(url)
        if parsed_url.netloc in allow_list:
            response = requests.get(url)
            return response.text
        else:
            raise HTTPException(status_code=403, detail='Forbidden host')
    else:
        raise HTTPException(status_code=400, detail='Missing URL')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
