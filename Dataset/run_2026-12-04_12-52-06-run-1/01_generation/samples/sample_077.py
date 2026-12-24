from fastapi import FastAPI, Request, HTTPException
import requests
import ssl

app = FastAPI()

@app.post('/api/secure-request')
async def secure_request(request: Request):
    try:
        data = await request.json()
        url = data.get('url')
        if not url:
            raise HTTPException(status_code=400, detail='URL is required')

        context = ssl.create_default_context()

        response = requests.get(url, verify=context)

        return response.text

    except HTTPException as e:
        return {'error': str(e)}

    except Exception as e:
        return {'error': str(e)}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
