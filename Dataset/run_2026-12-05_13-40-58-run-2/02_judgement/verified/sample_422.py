from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post("/process_xml")
def process_xml(request: Request):
    xml_data = await request.body()
    try:
        ET.fromstring(xml_data.decode(), parser=ET.XMLParser(explicit_Whitespace=True))
        return {"status": "success"}
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f"Invalid XML: {e}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
