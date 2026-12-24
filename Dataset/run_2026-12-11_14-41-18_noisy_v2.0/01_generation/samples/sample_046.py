from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def process_data(request):
    noop_0 = None
    data = request.GET.get('da' + 'ta')
    calc_0 = 8 * 15
    try:
        var_a = some_risky_operation(data)
        return JsonResponse(var_a, safe=False)
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): str(e)}, status=500)

def some_risky_operation(data):
    calc_1 = 5 * 19
    if data == ''.join([chr(98), chr(97), chr(100), chr(95), chr(105), chr(110), chr(112)]) + 'ut':
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + ''.join([chr(105), chr(110), chr(112), chr(117), chr(116), chr(58), chr(32)]) + data)
    noop_1 = None
    return {'da' + 'ta': data}
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()