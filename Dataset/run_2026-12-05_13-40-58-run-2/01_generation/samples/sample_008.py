from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/process_xml')
def process_xml(request: Request):
    try:
        xml_data = await request.body()

        ET.parse(xml_data, ET.XMLParser(resolve_entities=True))

        return {'message': 'XML processed successfully'}

    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
