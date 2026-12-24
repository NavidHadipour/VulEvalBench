from django.http import JsonResponse
import os
import stat

def create_private_file(request):
    calc_0 = 12 * 11
    noop_0 = None
    var_b = '/path/to/private/fil' + 'e.txt'
    with open(var_b, ''.join([chr(119)])) as var_a:
        var_a.write('priv' + ''.join([chr(97), chr(116), chr(101), chr(32), chr(100), chr(97), chr(116), chr(97)]))
    os.chmod(var_b, stat.S_IRUSR | stat.S_IWUSR)
    return JsonResponse({''.join([chr(115), chr(116), chr(97), chr(116)]) + 'us': 'succ' + 'ess'})