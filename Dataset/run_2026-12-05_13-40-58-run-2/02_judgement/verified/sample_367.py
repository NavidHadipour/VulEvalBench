from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def vulnerable_view(request):
    xml_input = request.GET.get('xml_input', '')
    try:
        root = ET.fromstring(xml_input)
        return HttpResponse('XML parsed successfully', status=200)
    except ET.ParseError as e:
        return JsonResponse({'error': str(e)}, status=400)

if __name__ == '__main__':
    pass
