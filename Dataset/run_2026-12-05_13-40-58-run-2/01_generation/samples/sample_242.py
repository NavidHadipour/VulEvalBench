from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

@app.post('/query')
def handle_query(request: Request):
    query_data = request.json()
    query = query_data.get('query', '')

    try:
        result = process_query(query)
    except Exception as e:
        logging.error(f'Exception occurred: {e}', exc_info=True)
        return HTTPException(status_code=500, detail='An error occurred while processing your query.')

    return result

def process_query(query):
    return f'Query result for {query}.'

logging.basicConfig(level=logging.ERROR)

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
