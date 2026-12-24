from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def safe_xml_parser(request):
    try:
        xml_data = request.GET.get('xml_data', '').encode('utf-8')
        parser = ET.XMLParser(remove_blank_text=True, resolve_entities=False, strip_cdata=True)
        root = ET.fromstring(xml_data, parser)
        return JsonResponse({'status': 'success', 'data': root.tag})
    except ET.ParseError as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

def view(request):
    return render(request, 'index.html')
