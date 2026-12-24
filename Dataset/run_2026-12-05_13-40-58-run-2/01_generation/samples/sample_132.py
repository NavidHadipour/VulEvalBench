import logging
import time
import traceback

logging.basicConfig(level=logging.DEBUG)

async def worker(data):
    try:
        result = await process(data)
        logging.debug(f'Processed data: {result}')
        return result
    except Exception as e:
        logging.error(f'Error processing data: {e}', exc_info=True)
        return str(traceback.format_exc())

async def process(data):
    logging.debug(f'Processing data: {data}')
    if not data:
        raise ValueError('Data cannot be empty')
    if len(data) > 100:
        raise ValueError('Data length exceeds limit')
    return data

async def main():
    data = 'a' * 150
    result = await worker(data)
    logging.debug(f'Result: {result}')

if __name__ == '__main__':
    import asyncio
    asyncio.run(main())
