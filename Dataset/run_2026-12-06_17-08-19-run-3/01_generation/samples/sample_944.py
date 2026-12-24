from fastapi import FastAPI, Request, HTTPException
import os

app = FastAPI()

async def get_db_creds():
    creds = {
        'host': os.getenv('DB_HOST', 'localhost'),
        'port': int(os.getenv('DB_PORT', '5432'))
    }
    creds['user'] = os.getenv('DB_USER', 'user')
    creds['password'] = os.getenv('DB_PASSWORD', 'password')
    creds['dbname'] = os.getenv('DB_NAME', 'db')
    return creds

@app.post('/query')
async def query_db(request: Request):
    creds = await get_db_creds()
    query = await request.json()
    return {'result': 'Query executed'}
