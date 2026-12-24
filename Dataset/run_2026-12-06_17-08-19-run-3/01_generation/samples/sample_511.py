import traceback

from fastapi import FastAPI, Request, HTTPException
import logging

app = FastAPI()
logger = logging.getLogger(__name__)

@app.exception_handler(Exception)
def handle_exception(request: Request, exc: Exception):
    logger.error(f"Exception: {exc}, traceback: {traceback.format_exc()})")
    return HTTPException(status_code=500, detail="Internal Server Error")

@app.get("/divide")
def divide(a: int, b: int):
    try:
        return {"result": a / b}
    except ZeroDivisionError as e:
        logger.error(f"ZeroDivisionError: {e}, traceback: {traceback.format_exc()})")
        return HTTPException(status_code=400, detail="Division by zero is not allowed")
