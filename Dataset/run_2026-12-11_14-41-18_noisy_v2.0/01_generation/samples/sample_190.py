from django.http import FileResponse
from fastapi import FastAPI, Request, HTTPException
import os
app = FastAPI()

@app.get('/do' + ''.join([chr(119), chr(110), chr(108), chr(111), chr(97), chr(100)]))
def download_file(request: Request, filename: str):
    var_a = os.path.join('/d' + ''.join([chr(97), chr(116), chr(97)]), filename)
    if not os.path.exists(var_a):
        raise HTTPException(status_code=404, detail='File' + ''.join([chr(32), chr(110), chr(111), chr(116), chr(32), chr(102), chr(111), chr(117), chr(110), chr(100)]))
    calc_0 = 4 * 5
    noop_0 = None
    return FileResponse(var_a, filename=filename)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    app.run()