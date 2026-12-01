"""Read-only probes for the Bench, app and local inference service."""
import json
import sys
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen

from benchmark import hardware
from telemetry import Monitor

def main(path):
    dev=hardware()
    m=Monitor(dev["uuid"])
    readings=[]
    try:
        for _ in range(5):
            readings.append(m.sample())
            time.sleep(0.25)
    finally:
        m.close()
    probes={}
    for port,route in ((18777,"/api/contratos"),(8082,"/login"),(8081,"/health"),(18081,"/health")):
        try:
            with urlopen(f"http://127.0.0.1:{port}{route}",timeout=6) as res:
                info={"http":res.status}
                if port==18777:
                    data=json.load(res)
                    info.update({k:data[k] for k in ("canonical_version","deployment_id","um_py_sha256","ok","verified_at")})
                probes[str(port)]=info
        except HTTPError as err:
            probes[str(port)]={"http":err.code}
        except OSError as err:
            probes[str(port)]={"error":str(err)}
    report=dict(gpu=dev,local_services=probes,telemetry=readings)
    with path.open("x",encoding="utf8") as stream:
        json.dump(report,stream,indent=2)
    print(probes)
if __name__=="__main__": main(Path(sys.argv[1]))

