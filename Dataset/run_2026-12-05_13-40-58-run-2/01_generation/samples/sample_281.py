from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
def secure_xml_parse(xml_content):
    parser = ET.XMLParser(remove_blank_text=True, resolve_entities=False)
    try:
        root = ET.fromstring(xml_content, parser=parser)
        return root
    except ET.ParseError:
        return None

def my_view(request):
    if request.method == 'GET':
        xml_data = request.GET.get('xml_data', '')
        secure_root = secure_xml_parse(xml_data)
        if secure_root is not None:
            return JsonResponse({'status': 'success', 'data': ET.tostring(secure_root, encoding='unicode')})
        else:
            return JsonResponse({'status': 'error', 'message': 'Invalid XML'}, status=400)

    return HttpResponse('Invalid request method', status=405)
