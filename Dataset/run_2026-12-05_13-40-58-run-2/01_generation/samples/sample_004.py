from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

def parse_xml(request: Request) -> None:
    xml_data = await request.body()
    try:
        ET.fromstring(xml_data.decode('utf-8'))
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail='Invalid XML data')

@app.post('/parse_xml')
def parse_xml_endpoint(request: Request) -> None:
    parse_xml(request)
