import subprocess, json
from prepare_mobile import REPO as repo, BRANCH as branch
remote_name = 'rotolimiguel-iald/iald-app'

def call(*command):
    result = subprocess.run(command, capture_output=True, timeout=100)
    if result.returncode:
        raise RuntimeError(f'{command[0]} failed: {result.returncode}. Reconcile the receipt first.')
    return result.stdout


def git(*args):
    return call('git', '-C', str(repo), *args)


def remote_tip():
    if json.loads(call('gh', 'repo', 'view', remote_name, '--json', 'isPrivate,nameWithOwner')) != {'isPrivate': True, 'nameWithOwner': remote_name}:
        raise ValueError('Wrong publication destination')
    for flags in ([], ['--push']):
        urls = git('remote','get-url','--all',*flags,'origin').decode().splitlines()
        if len(urls) != 1 or urls[0] not in ('https://github.com/'+remote_name+'.git', 'git@github.com:'+remote_name+'.git'):
            raise ValueError('Wrong Git origin')
    value, ref = git('ls-remote','--exit-code','--heads','origin',branch).decode().split()
    if ref != branch:
        raise ValueError('Wrong remote branch')
    return value


