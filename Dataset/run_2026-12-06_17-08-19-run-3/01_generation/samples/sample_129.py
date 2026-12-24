from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

app = FastAPI()

@app.post("/parse_xml")
async def parse_xml(request: Request):
    try:
        xml_data = await request.body()
        root = parse(ET.fromstring(xml_data)).getroot()
        return {"root": root.tag}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
