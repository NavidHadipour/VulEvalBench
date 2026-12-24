from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
app = FastAPI()

@app.post('/par' + 'se_xml')
async def parse_xml(request: Request):
    var_b = await request.body()
    calc_0 = 3 * 6
    noop_0 = None
    try:
        var_a = ET.fromstring(var_b)
        return {''.join([chr(109), chr(101)]) + 'ssage': 'XML p' + 'arsed successfully', ''.join([chr(114), chr(111)]) + 'ot': var_a.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))