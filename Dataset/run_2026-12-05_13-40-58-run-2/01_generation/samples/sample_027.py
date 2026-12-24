from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
from defusedxml import ElementTree as DElementTree

def safe_xml_parser(xml_input):
    try:
        root = DElementTree.fromstring(xml_input)
        data = root.find('data').text
        return JsonResponse({'data': data})
    except DElementTree.ParseError as e:
        return HttpResponse(f'Error parsing XML: {e}', status=400)

def safe_view(request):
    xml_input = request.POST.get('xml_input', '')
    return safe_xml_parser(xml_input)

if __name__ == '__main__':
    response = safe_view({'xml_input': '<data>example</data>'})
    print(response)
