from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def parse_xml(request):
    xml_data = request.POST.get('xml_data')
    if not xml_data:
        return JsonResponse({'error': 'No XML data provided'}, status=400)

    try:
        ET.fromstring(xml_data)
        return JsonResponse({'status': 'success'}, status=200)
    except ET.ParseError as e:
        return JsonResponse({'error': str(e)}, status=400)


if __name__ == '__main__':
    parse_xml(None)
