from fastapi import FastAPI, Request, HTTPException
import html

app = FastAPI()

def process_data(data: str):
    processed = data.upper()
    return processed

@app.post('/process')
def process_endpoint(request: Request):
    try:
        data = (await request.json()).get('data', '')

        response = f"<p>Processed Data: {data}</p>"

        safe_data = html.escape(data)

        response = f"<p>Processed Data: {safe_data}</p>"

        return response

    except HTTPException as e:
        return HTTPException(status_code=e.status_code, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
