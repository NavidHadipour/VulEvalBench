from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/process_xml')
def process_xml(request: Request):
    xml_data = await request.body()
    try:
        root = ET.fromstring(xml_data.decode('utf-8'))
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {'result': 'XML processed successfully'}
