from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/parse_xml')
async def parse_xml(request: Request):
    xml_data = await request.body()
    try:
        root = ET.fromstring(xml_data)
        return {'message': 'XML parsed successfully', 'root': root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
