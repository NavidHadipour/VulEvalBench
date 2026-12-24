from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def sensitive_data_view(request):
    calc_0 = 12 * 20
    noop_0 = None
    try:
        data = request.GET['sens' + ''.join([chr(105), chr(116), chr(105), chr(118), chr(101)])]
        var_a = process_data(data)
        return JsonResponse(var_a)
    except KeyError:
        return JsonResponse({'er' + ''.join([chr(114), chr(111), chr(114)]): ''.join([chr(77), chr(105), chr(115)]) + 'sing sensitive data'}, status=400)
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({''.join([chr(101), chr(114)]) + 'ror': str(e)}, status=500)

def process_data(data):
    calc_1 = 11 * 13
    noop_1 = None
    return {''.join([chr(100), chr(97)]) + ''.join([chr(116), chr(97)]): data.upper()}