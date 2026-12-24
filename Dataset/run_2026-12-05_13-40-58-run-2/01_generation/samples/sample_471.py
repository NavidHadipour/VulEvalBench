from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
from defusedxml import ElementTree

app = FastAPI()

def parse_xml(xml_data):
    try:
        parsed_xml = ElementTree.fromstring(xml_data, forbid_external=True)
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return parsed_xml

@app.post('/parse-xml')
def parse_xml_endpoint(request: Request):
    xml_data = await request.body()
    parsed_xml = parse_xml(xml_data)
    return {'parsed_xml': ET.tostring(parsed_xml, encoding='unicode', method='xml')}
