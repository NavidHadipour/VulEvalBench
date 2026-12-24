from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as DTE

app = FastAPI()

@app.get('/safe-xml')
def safe_xml(request: Request):
    try:
        xml_data = request.query_params.get('xml_data')
        parsed_xml = DTE.fromstring(xml_data)
        result = parsed_xml.find('result').text
        return {'result': result}
    except (DTE.ParseError, ET.ParseError, KeyError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/unsafe-xml')
def unsafe_xml(request: Request):
    try:
        xml_data = request.query_params.get('xml_data')
        parsed_xml = ET.fromstring(xml_data)
        result = parsed_xml.find('result').text
        return {'result': result}
    except (ET.ParseError, KeyError) as e:
        raise HTTPException(status_code=400, detail=str(e))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
