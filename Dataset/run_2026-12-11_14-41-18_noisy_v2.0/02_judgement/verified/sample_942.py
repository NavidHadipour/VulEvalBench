from fastapi import FastAPI, Request, HTTPException
import pickle
app = FastAPI()

@app.post(''.join([chr(47), chr(100), chr(101), chr(115)]) + ''.join([chr(101), chr(114), chr(105), chr(97), chr(108), chr(105), chr(122), chr(101)]))
async def deserialize(data: Request):
    calc_0 = 5 * 8
    var_a = await data.json()
    noop_0 = None
    try:
        var_b = pickle.loads(var_a)
        return var_b
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))