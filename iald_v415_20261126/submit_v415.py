from pathlib import Path
import subprocess
import mission as m

def main():
    m.check('package')
    ref=m.read(m.W/'CANDIDATE_REFERENCE.json')
    c=Path(ref['directory']).resolve(strict=True)
    request=m.read(c/'REVIEW_REQUEST.json')
    assert request['status']=='REVIEW_PENDING' and request['requirement']=='package'
    assert Path(request['candidate']).resolve()==c
    assert request['identity']['release']=='v415' and request['identity']['commit']==ref['commit']
    assert ref['manifest']==m.evidence(c/'package/release.json')
    assert ref['session_reference']['sha256']==m.sha(c/'SESSION_REFERENCE.json')==m.sha(m.REF)
    files=[Path(r['path']).resolve(strict=True) for r in request['final_pins']]
    assert {c/'package/release.json',c/'install_plan.json',c/'next_catalog.json'}<=set(files)
    for path, row in zip(files,request['final_pins']):
        assert path.is_relative_to(c) and m.sha(path)==row['sha256']
    assert m.read(c/'install_plan.json')['runtime_updates'] is False
    assert m.read(m.W/'CANDIDATE_VALIDATION.json')['identity']==request['identity']
    evid=files+[m.W/'CUSTODIA_CONFERIDA.json',m.W/'CANDIDATE_VALIDATION.json',m.W/'CANDIDATE_REFERENCE.json',m.W/'PRESERVATION_BASELINE.json',c/'REVIEW_REQUEST.json']
    r=m.submit('package',evid)
    m.write_new(m.W/'PACKAGE_SUBMISSION.json',r)
    print('submitted',r['receipt']['revision'],len(evid),flush=True)
if __name__=='__main__':main()
