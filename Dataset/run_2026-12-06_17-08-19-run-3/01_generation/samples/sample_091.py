from fastapi import FastAPI, Request, HTTPException
import logging
import traceback

app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    logger.error(f"Unhandled exception: {traceback.format_exc()}")
    return HTTPException(status_code=500, detail="Internal server error")

@app.get("/divide")
def divide(num1: int, num2: int):
    try:
        result = num1 / num2
        return result
    except Exception as e:
        logger.error(f"Division error: {e}")
        return HTTPException(status_code=400, detail="Invalid input")
