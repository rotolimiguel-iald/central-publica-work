"""Public v417, direct default API versus startup and pilot, same process."""
from pathlib import Path
import sys,inspect,gc,weakref
sys.path.insert(0,str(Path(__file__).resolve().parent))
from retained import L,Snapshot,versions,PTR,clock,times,stamp,rss,old,exact,report,verify,pin,s
assert sys.argv[1]=='B'
assert inspect.signature(Snapshot.capture).parameters['prime_public_index'].default is False
assert inspect.signature(Snapshot.capture).parameters['expected_pointer'].default is None
verify()
boot=Snapshot.capture(PTR,prime_public_index=True)
published=boot.catalog._index
assert published is s._public_lean[1]
t0=clock()
public=Snapshot.capture(PTR)
t1=clock()
assert public.catalog._index is not None and public.catalog._index is not published
assert public.catalog._index is not s._public_lean[1] and published is s._public_lean[1]
ordinary=exact(public,public.catalog.search('the_angle_is_the_projection'))
assert ordinary==old['fingerprints']
weak=weakref.ref(public)
del public
gc.collect()
assert weak() is None
pilot=Snapshot.capture(PTR,expected_pointer=PTR.read_bytes())
assert pilot.catalog._index is published and pilot.catalog is not boot.catalog
selected=exact(pilot,pilot.catalog.search('the_angle_is_the_projection'))
assert ordinary==selected
verify()
report(L/"NONPILOT.json",{"scope":"v417 fresh process","identity":boot.check()["release"],
    "default_call_separate":True,"public_capture_ms":times(t0,t1),"pilot_identity_restored":True,
    "separate_catalogs":True,"fingerprints":ordinary,"test_sha256":pin(Path(__file__).resolve()),"memory":rss()})
print("ordinary index separate, 13 matches, pilot uses startup")

