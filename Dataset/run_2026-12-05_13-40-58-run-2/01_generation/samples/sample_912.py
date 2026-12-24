from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post("/parse-xml")
def parse_xml(request: Request):
    try:
        xml_content = await request.body()
        tree = ET.parse(xml_content)
        root = tree.getroot()
        print(root.tag)
        return {"root_tag": root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/parse-xml-safe")
def parse_xml_safe(request: Request):
    try:
        xml_content = await request.body()
        parser = ET.XMLParser(entity_expansion=False)
        tree = ET.parse(xml_content, parser)
        root = tree.getroot()
        print(root.tag)
        return {"root_tag": root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/parse-xml-safe-defusedxml")
def parse_xml_safe_defusedxml(request: Request):
    try:
        xml_content = await request.body()
        from defusedxml import ElementTree as defusedxml_ET
        tree = defusedxml_ET.parse(xml_content)
        root = tree.getroot()
        print(root.tag)
        return {"root_tag": root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
