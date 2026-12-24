from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def sensitive_operation(request):
    calc_0 = 6 * 3
    noop_0 = None
    try:
        var_a = some_database_query()
        return JsonResponse(var_a)
    except Exception as e:
        logger.error(''.join([chr(69), chr(114), chr(114), chr(111), chr(114), chr(32), chr(100), chr(117), chr(114), chr(105), chr(110), chr(103)]) + ' operation: %s', traceback.format_exc())
        return HttpResponse(''.join([chr(65), chr(110), chr(32), chr(101), chr(114), chr(114), chr(111), chr(114), chr(32), chr(111), chr(99)]) + 'curred', status=500)

def some_database_query():
    calc_1 = 13 * 17
    noop_1 = None
    raise ValueError(''.join([chr(68), chr(97), chr(116), chr(97), chr(98), chr(97), chr(115), chr(101), chr(32), chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]))