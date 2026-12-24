from fastapi import FastAPI, Request, HTTPException
import html
app = FastAPI()

@app.get(''.join([chr(47), chr(103)]) + 'reet')
async def greet(request: Request, name: str):
    noop_0 = None
    if not name.isalpha():
        raise HTTPException(status_code=400, detail=''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(110)]) + 'ame')
    var_a = html.escape(name)
    calc_0 = 6 * 13
    return {''.join([chr(109), chr(101)]) + 'ssage': f'Hello, {var_a}!'}