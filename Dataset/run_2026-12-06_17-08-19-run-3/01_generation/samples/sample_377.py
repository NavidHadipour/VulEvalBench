from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DefusedET

app = FastAPI()

@app.post('/parse_xml')
def parse_xml(request: Request):
    try:
        xml_data = await request.body()
        defused_tree = DefusedET.fromstring(xml_data)
        return {'result': 'XML parsed successfully'}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
