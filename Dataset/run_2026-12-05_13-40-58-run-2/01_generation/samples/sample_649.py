from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET
import defusedxml.ElementTree as deET

def xml_parser(xml_string):
    try:
        xml_tree = deET.fromstring(xml_string)
        root = xml_tree.getroot()
        return root.tag
    except Exception as e:
        return str(e)


def my_view(request):
    if request.method == 'POST':
        xml_data = request.POST.get('xml_data', '')
        result = xml_parser(xml_data)
        return HttpResponse(result)
    else:
        return render(request, 'my_template.html')
