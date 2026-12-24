from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

app = FastAPI()

@app.post("/process_xml")
def process_xml(request: Request):
    xml_data = await request.body()
    try:
        tree = parse(xml_data)
        root = tree.getroot()
        return {"root_element": root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
