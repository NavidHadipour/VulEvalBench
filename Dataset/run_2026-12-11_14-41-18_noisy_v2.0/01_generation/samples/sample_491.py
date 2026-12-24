from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get('/fi' + 'le')
async def download_file(request: Request, filename: str):
    calc_0 = 19 * 8
    var_a = os.path.join('./fil' + ''.join([chr(101), chr(115)]), filename)
    noop_0 = None
    with open(var_a, ''.join([chr(114), chr(98)])) as var_b:
        return var_b.read()
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    app.run()