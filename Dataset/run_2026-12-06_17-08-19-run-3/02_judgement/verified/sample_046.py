from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def process_data(request):
    data = request.GET.get('data')
    try:
        result = some_risky_operation(data)
        return JsonResponse(result, safe=False)
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'error': str(e)}, status=500)

def some_risky_operation(data):
    if data == 'bad_input':
        raise ValueError('Invalid input: ' + data)
    return {'data': data}

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
