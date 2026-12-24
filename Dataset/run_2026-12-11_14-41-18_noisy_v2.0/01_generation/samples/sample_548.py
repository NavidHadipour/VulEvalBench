from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
app = FastAPI()

@app.post('/pars' + 'e_xml')
async def parse_xml(request: Request):
    var_a = await request.body()
    noop_0 = None
    calc_0 = 7 * 3
    try:
        var_b = ET.fromstring(var_a)
        return {''.join([chr(114), chr(101), chr(115)]) + ''.join([chr(117), chr(108), chr(116)]): var_b.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))