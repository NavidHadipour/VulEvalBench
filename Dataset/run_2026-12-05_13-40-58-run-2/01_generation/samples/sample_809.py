from fastapi import FastAPI, Request, HTTPException
from xml.etree.ElementTree import fromstring
import defusedxml

app = FastAPI()

def parse_xml(xml_data: str):
    parser = defusedxml.ElementTree.XMLParser
    try:
        root = parser.fromstring(xml_data)
        return root
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post('/parse_xml')
def parse(request: Request):
    xml_data = await request.body()
    try:
        root = parse_xml(xml_data)
        return {'result': 'XML parsed successfully'}
    except HTTPException as e:
        return {'error': str(e)}
