"""Check the protected APK download route without credentials or automatic redirect following."""
from http.client import HTTPConnection, HTTPSConnection
from urllib.parse import urlsplit
import sys
from prepare_mobile import *

def inspect(origin, name):
    uri=urlsplit(origin)
    cls=HTTPSConnection if uri.scheme=='https' else HTTPConnection
    client=cls(uri.netloc,timeout=18)
    try:
        client.request('GET','/downloads/'+name,headers={'Range':'bytes=0-3','Accept-Encoding':'identity'})
        res=client.getresponse()
        prefix=res.read(4)
        login=urlsplit(res.getheader('Location') or '').path.startswith('/login')
        blocked=(res.status in (401,403) or (res.status in (301,302,303,307,308) and login))
        require(blocked and not prefix.startswith(b'PK'),'Anonymous access guard not verified')
        return {'origin':origin,'status':res.status,'login_redirect':login}
    finally:
        client.close()

if __name__=='__main__':
    require(sys.argv[1] in ('previous','current'),'Unexpected phase')
    state=read(HERE/'PREFLIGHT.json')['baseline']
    code=state['current_android' if sys.argv[1]=='previous' else 'android']
    name='IALD-4.1-'+str(code)+'.apk'
    checks=[inspect(origin,name) for origin in ('http://127.0.0.1:8082','https://demo.iald.ia.br')]
    report(HERE/('CHANNEL_'+str(code)+'.json'),{'name':name,'checks':checks})
    print(name,checks)
