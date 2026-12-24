from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
app = FastAPI()

@app.post(''.join([chr(47), chr(112), chr(97), chr(114)]) + 'se')
async def parse_xml(request: Request):
    calc_0 = 15 * 8
    noop_0 = None
    try:
        var_b = await request.body()
        var_a = ET.fromstring(var_b)
        return {'ro' + ''.join([chr(111), chr(116)]): var_a.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))