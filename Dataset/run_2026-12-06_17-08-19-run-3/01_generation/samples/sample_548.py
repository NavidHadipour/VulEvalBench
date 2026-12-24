from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/parse_xml')
async def parse_xml(request: Request):
    xml_data = await request.body()
    try:
        tree = ET.fromstring(xml_data)
        return {'result': tree.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
