from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

def parse_xml(xml_input):
    ET.set_default_parser(ET.XMLParser(dtd_validation=False, resolve_entities=False))
    try:
        root = ET.fromstring(xml_input)
        return root
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {e}')

@app.post('/parse_xml')
def parse_xml_endpoint(request: Request):
    xml_input = request.json().get('xml_input', '')
    if not xml_input:
        raise HTTPException(status_code=400, detail='XML input is required')
    try:
        root = parse_xml(xml_input)
        print('XML parsed successfully')
        return {'message': 'XML parsed successfully', 'root': ET.tostring(root, encoding='unicode')}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {e}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
