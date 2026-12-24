from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

logging.basicConfig(level=logging.INFO)

@app.get('/query-results')
def get_query_results(query: str):
    try:
        result = simulate_query(query)
        return {'message': 'Query results fetched successfully'}

    except Exception as e:
        logging.error(f'An error occurred: {traceback.format_exc()}')
        return {'message': 'An error occurred while fetching query results'}


def simulate_query(query):
    if query == 'error_query':
        raise ValueError('Simulated error during query execution')
    return f'Query results for: {query}'
