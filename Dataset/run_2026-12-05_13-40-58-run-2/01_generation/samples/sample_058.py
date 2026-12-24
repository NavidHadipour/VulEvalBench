from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/parse_xml')
async def parse_xml(request: Request):
    xml_data = await request.body()
    tree = ET.fromstring(xml_data)
    root = tree.getroot()

    for child in root:
        print(child.tag, child.attrib)

    return {'message': 'XML parsed successfully'}
