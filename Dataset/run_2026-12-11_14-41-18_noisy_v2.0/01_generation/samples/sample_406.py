from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
app = FastAPI()

@app.post('/pars' + 'e_xml')
def parse_xml(request: Request):
    var_a = await request.body()
    calc_0 = 9 * 7
    try:
        var_b = ET.fromstring(var_a)
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
    noop_0 = None
    return {'ro' + 'ot': var_b.tag}