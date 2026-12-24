from fastapi import FastAPI, Request, HTTPException
import pickle
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100), chr(101), chr(115)]) + 'erialize')
async def deserialize_data(request: Request):
    calc_0 = 3 * 15
    noop_0 = None
    var_a = await request.body()
    try:
        var_b = pickle.loads(var_a)
        return var_b
    except pickle.UnpicklingError as e:
        raise HTTPException(status_code=400, detail=str(e))
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    import uvicorn
    uvicorn.run(app, host='12' + ''.join([chr(55), chr(46), chr(48), chr(46), chr(48), chr(46), chr(49)]), port=8000)