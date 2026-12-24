from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.get('/api/data')
def get_data(request: Request):
    try:
        data = request.query_params['id']
        result = f'Successfully retrieved data with ID: {data}'
        return {result}
    except Exception as e:
        logging.error(traceback.format_exc())
        return HTTPException(status_code=500, detail='An error occurred while processing the request.')

if __name__ == '__main__':
    logging.basicConfig(level=logging.ERROR)
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
