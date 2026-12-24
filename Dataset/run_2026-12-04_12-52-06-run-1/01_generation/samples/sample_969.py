from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.get('/data')
async def get_data(request: Request):
    data = await request.json()

    try:
        parsed_data = json.loads(data)

        result = parsed_data.get('key', 'default_value')

        return {'message': result}

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON format')

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
