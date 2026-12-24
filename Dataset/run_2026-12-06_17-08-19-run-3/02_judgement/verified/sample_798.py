from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/parse_xml')
def parse_xml(request: Request):
    xml_data = await request.body()
    try:
        root = ET.fromstring(xml_data)
    except ET.ParseError:
        raise HTTPException(status_code=400, detail='Invalid XML')
    return {'root': root.tag}
