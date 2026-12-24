from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post("/parse")
async def parse_xml(request: Request):
    try:
        xml_data = await request.body()
        root = ET.fromstring(xml_data)
        return {"root": root.tag}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
