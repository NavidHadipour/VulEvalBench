from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()

async def get_user_details(user_id: str) -> dict:
    try:
        return {
            'id': user_id,
            'name': 'John Doe',
            'email': 'john.doe@example.com'
        }
    except Exception as e:
        logging.error(traceback.format_exc())
        return {'error': 'Internal server error'}
