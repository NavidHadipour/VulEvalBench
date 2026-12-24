from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
import os

app = FastAPI()

@app.post('/process_xml')
async def process_xml(request: Request):
    try:
        xml_content = await request.body()
        parser = ET.XMLParser(resolve_entities=False, strip_cdata=False)
        root = ET.fromstring(xml_content, parser=parser)
        print(f'Root tag: {root.tag}')
        return {'status': 'success', 'message': 'XML processed successfully'}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f'Error processing XML: {str(e)}')

if __name__ == '__main__':
    app.run(debug=False)
