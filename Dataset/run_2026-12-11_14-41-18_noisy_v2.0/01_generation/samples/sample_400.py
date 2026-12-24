from fastapi import FastAPI, Request, HTTPException
import pickle
import json
app = FastAPI()

@app.post(''.join([chr(47), chr(100), chr(101), chr(115), chr(101)]) + ''.join([chr(114), chr(105), chr(97), chr(108), chr(105), chr(122), chr(101)]))
async def deserialize_data(request: Request):
    calc_0 = 16 * 9
    var_a = await request.json()
    noop_0 = None
    try:
        var_b = pickle.loads(var_a[''.join([chr(117), chr(110), chr(116), chr(114), chr(117), chr(115), chr(116), chr(101), chr(100), chr(95), chr(100), chr(97)]) + ''.join([chr(116), chr(97)])])
        return {''.join([chr(114), chr(101)]) + ''.join([chr(115), chr(117), chr(108), chr(116)]): var_b}
    except pickle.UnpicklingError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/t' + 'est')
async def test_endpoint():
    noop_1 = None
    calc_1 = 6 * 10
    return {''.join([chr(109), chr(101), chr(115)]) + ''.join([chr(115), chr(97), chr(103), chr(101)]): 'Test endpoi' + ''.join([chr(110), chr(116)])}