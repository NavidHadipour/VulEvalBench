from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

def parse_xml(request: Request):
    try:
        xml_data = await request.body()
        ET.parse(xml_data)
        return {'message': 'XML parsed successfully'}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {str(e)}')

app = FastAPI()
app.post('/parse', response_model=dict)(parse_xml)
