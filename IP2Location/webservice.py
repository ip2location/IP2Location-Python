import re
import json
import warnings

import http.client
import urllib.parse

from IP2Location._utils import u, is_ipv4, is_ipv6, is_valid_ip  # noqa: F401 (kept so existing imports still work)

def urlencode(x):
    return urllib.parse.urlencode(x)

def httprequest(x, usessl, timeout=30):
    conn = None
    try:
        if usessl:
            conn = http.client.HTTPSConnection("api.ip2location.com", timeout=timeout)
        else:
            conn = http.client.HTTPConnection("api.ip2location.com", timeout=timeout)
        conn.request("GET", "/v2/?" + x)
        res = conn.getresponse()
        status, body = res.status, res.read()
    except (OSError, http.client.HTTPException) as e:
        raise IP2LocationAPIError("Request failed: %s: %s" % (type(e).__name__, e))
    finally:
        if conn is not None:
            conn.close()

    try:
        data = json.loads(body.decode('utf-8'))
    except ValueError:
        data = None
    if status != 200:
        # Keep the API's own error message when it sends one
        message = data.get('response') if isinstance(data, dict) else None
        raise IP2LocationAPIError(message or "HTTP error %d" % status)
    if not isinstance(data, dict):
        raise IP2LocationAPIError("Invalid response from server")
    return data

class IP2LocationWebService(object):
    ''' IP2Location web service '''
    def __init__(self,apikey,package,usessl=True,timeout=30):
        if ((re.match(r"^[0-9A-Z]{10}$", apikey) == None) and (apikey != 'demo')):
            raise ValueError("Please provide a valid IP2Location web service API key.")
        if (re.match(r"^WS[0-9]+$", package) == None):
            package = 'WS1'
        self.apikey = apikey
        self.package = package
        if usessl is False:
            warnings.warn("usessl=False is deprecated: it sends your API key over plain HTTP.", DeprecationWarning, stacklevel=2)
        self.usessl = usessl is not False
        self.timeout = timeout
    
    def lookup(self,ip,addons=[],language='en'):
        '''This function will look the given IP address up in IP2Location web service.'''
        parameters = urlencode((("key", self.apikey), ("ip", ip), ("package", self.package), ("addon", ','.join(addons)), ("lang", language)))
        response = httprequest(parameters, self.usessl, self.timeout)
        # if ('response' in response):
        if (('response' in response) and (response['response'] != 'OK')):
            raise IP2LocationAPIError(response['response'])
        return response

    def getcredit(self):
        '''Get the remaing credit in your IP2Location web service account.'''
        parameters = urlencode((("key", self.apikey), ("check", True)))
        response = httprequest(parameters, self.usessl, self.timeout)
        if ('response' not in response):
            return 0
        return response['response']
  
class IP2LocationAPIError(Exception):
    """Raise for IP2Location API Error Message"""