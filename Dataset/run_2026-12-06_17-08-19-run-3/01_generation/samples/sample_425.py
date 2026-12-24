from django.http import JsonResponse
from django.shortcuts import render
import xml.etree.ElementTree as ET

def process_xml(request):
    xml_data = request.POST.get('xml_data')
    root = ET.fromstring(xml_data)
    data = {'tag': root.tag, 'text': root.text}
    return JsonResponse(data)

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.conf import settings
    settings.configure(
        DEBUG=True,
        ROOT_URLCONF=__name__,
    )
    from django.core.management import execute_from_command_line
    execute_from_command_line()
