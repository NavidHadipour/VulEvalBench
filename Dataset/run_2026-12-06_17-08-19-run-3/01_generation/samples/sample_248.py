from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

app = FastAPI()

@app.post('/xml-validate')
def validate_xml(request: Request):
    try:
        xml_data = await request.body()
        tree = parse(xml_data)
        return {'status': 'success', 'message': 'XML is valid'}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
