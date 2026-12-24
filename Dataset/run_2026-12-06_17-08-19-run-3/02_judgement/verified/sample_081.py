from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml.ElementTree import parse

def process_xml(request):
    xml_data = request.POST.get('xml_data')
    try:
        root = parse(ET.fromstring(xml_data))
        return JsonResponse({'message': 'XML processed successfully'}, status=200)
    except ET.ParseError:
        return JsonResponse({'error': 'Invalid XML'}, status=400)

def index(request):
    if request.method == 'POST':
        return process_xml(request)
    return render(request, 'index.html')

if __name__ == '__main__':
    pass
