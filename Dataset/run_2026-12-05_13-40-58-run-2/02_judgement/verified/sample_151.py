from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/process-xml')
async def process_xml(request: Request):
    xml_data = await request.body()
    try:
        root = ET.fromstring(xml_data)
        print(ET.tostring(root, encoding='unicode'))
    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {e}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
