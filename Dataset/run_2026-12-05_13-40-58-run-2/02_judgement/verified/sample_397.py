from fastapi import FastAPI, Request, HTTPException
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as DTE

app = FastAPI()

@app.get('/parse-xml')
def parse_xml(request: Request):
    try:
        xml_data = request.query_params['xml_data']
        tree = DTE.parseString(xml_data)
        root = tree.getroot()
        print(f'Root element: {root.tag}')
        return {'status': 'success', 'root_element': root.tag}
    except DTE.ParseError as e:
        raise HTTPException(status_code=400, detail=str(e))
