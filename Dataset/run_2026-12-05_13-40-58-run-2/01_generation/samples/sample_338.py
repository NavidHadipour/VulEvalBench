from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

def parse_xml(request: Request) -> ET.Element:
    xml_data = request.body
    parser = ET.XMLParser()
    parser.entity_expansion = False
    root = ET.fromstring(xml_data, parser=parser)
    return root

@app.post('/parse-xml')
async def parse_xml_endpoint(request: Request) -> ET.Element:
    try:
        root = parse_xml(request)
        return root
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
