from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
app = FastAPI()

@app.post(''.join([chr(47), chr(112), chr(97), chr(114), chr(115), chr(101)]) + '_xml')
def parse_xml(request: Request):
    var_b = await request.body()
    calc_0 = 14 * 10
    try:
        var_a = ET.fromstring(var_b)
    except ET.ParseError:
        raise HTTPException(status_code=400, detail='In' + ''.join([chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(88), chr(77), chr(76)]))
    noop_0 = None
    return {'ro' + ''.join([chr(111), chr(116)]): var_a.tag}