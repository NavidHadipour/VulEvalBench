from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

def parse_xml(request: Request) -> ET.Element:
    xml_content = await request.body()
    parser = ET.XMLParser(resolve_entities=False, forbid_dtd=True)
    return ET.fromstring(xml_content, parser)

@app.post('/process_xml')
def process_xml(request: Request) -> dict:
    try:
        root = parse_xml(request)
        return {'message': 'XML processed successfully', 'root': root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
