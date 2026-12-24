from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
def parse_xml(request: Request):
    try:
        xml_data = await request.body()
        parser = ET.XMLParser()
        parser.entity_expansion_limit = 0
        parser.dtd_validation = False
        root = ET.fromstring(xml_data, parser)
        return ET.tostring(root, encoding='unicode')
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {str(e)}')
app = FastAPI()
@app.post('/parse')
def parse(request: Request):
    return parse_xml(request)
