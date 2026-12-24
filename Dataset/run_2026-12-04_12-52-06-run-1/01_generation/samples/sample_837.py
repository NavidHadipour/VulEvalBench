from fastapi import FastAPI, Request, HTTPException
import json

app = FastAPI()

@app.post('/deserialize')
async def deserialize_data(request: Request):
    try:
        data = await request.json()

        parsed_data = json.loads(data)

        processed_data = parsed_data['processed_data']

        return {'result': processed_data}

    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail='Invalid JSON data')
    except KeyError:
        raise HTTPException(status_code=400, detail='Missing required key')
    except Exception as e:
        raise HTTPException(status_code=500, detail='An error occurred: ' + str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
