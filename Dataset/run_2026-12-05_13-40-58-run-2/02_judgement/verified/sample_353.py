from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.get('/parse-xml')
def parse_xml(request: Request):
    try:
        xml_data = request.query_params.get('xml_data', '')
        root = ET.fromstring(xml_data)
        return {'parsed_xml': ET.tostring(root, encoding='unicode')}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
