from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as ET

app = FastAPI()

@app.get('/parse_xml')
async def parse_xml(request: Request):
    xml_data = await request.body()
    try:
        ET.fromstring(xml_data, forbid_dtd=True, resolve_entities=False)
        return {'status': 'success'}
    except ET.ParseError as e:
        return HTTPException(status_code=400, detail=str(e))
