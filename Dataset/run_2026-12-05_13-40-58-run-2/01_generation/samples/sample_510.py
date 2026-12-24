from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as defused_etree




def my_view(request):
    if request.method == 'POST':
        xml_data = request.body.decode('utf-8')
        try:
            defused_etree.parse(xml_data, ET.XMLParser(resolve_entities=False, DTD_validation=False))

            root = ET.fromstring(xml_data)
            text = root.text

            return JsonResponse({'text': text})
        except ET.ParseError as e:
            return HttpResponse('Invalid XML: ' + str(e), status=400)
    else:
        return render(request, 'my_template.html')
