from fastapi import FastAPI, Request, HTTPException
import html

def process_input(request: Request) -> str:
    untrusted_input = await request.form.get('input')
    
    escaped_input = html.escape(untrusted_input)
    
    html_response = f'<h1>Processed Input</h1><p>{escaped_input}</p>'
    
    return html_response

app = FastAPI()

@app.get('/process')
def process_endpoint(request: Request) -> str:
    try:
        return process_input(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
