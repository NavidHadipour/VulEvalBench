from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET

app = FastAPI()

@app.post('/xml-parser')
def parse_xml(request: Request):
    try:
        xml_data = await request.body()

        parser = ET.XMLParser(entity_expansion=False)
        root = ET.fromstring(xml_data, parser=parser)

        print(f'Root tag: {root.tag}')

        return {'message': 'XML parsed successfully'}

    except ET.ParseError as e:
        raise HTTPException(status_code=400, detail=f'Invalid XML: {str(e)}')

    except Exception as e:
        raise HTTPException(status_code=500, detail=f'An error occurred: {str(e)}')

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
