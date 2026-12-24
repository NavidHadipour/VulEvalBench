from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.get('/xml')
def get_xml(request: Request):
    xml_input = request.query_params.get('xml')
    if not xml_input:
        raise HTTPException(status_code=400, detail='XML parameter is missing')

    try:
        root = ET.fromstring(xml_input)
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {e}')

    for child in root:
        print(child.tag, child.text)

    return {'message': 'XML processed successfully'}
