"""Secret generator holds the group assignment in a separate file until scoring is locked."""
import hashlib
import json
import secrets
import numpy as np
from model import BLOCKS, SHOTS, REPEATS, HERE, probabilities

def run():
    pre = json.loads((HERE/"PRE_REGISTRO.json").read_text(encoding="utf8"))
    for name, pin in pre["pinos"].items():
        assert hashlib.sha256((HERE/name).read_bytes()).hexdigest()==pin
    seed = secrets.randbits(128)
    rng=np.random.default_rng(seed)
    classes=rng.permutation(np.repeat(["D","R","QM"],REPEATS))
    ids=np.arange(len(classes),dtype=np.int64)
    counts=np.empty((len(classes),BLOCKS,2),dtype=np.int16)
    tables=np.array([probabilities(h) for h in (0,1)])
    family=(classes=="R").astype(int)
    common=rng.integers(tables.shape[1],size=len(classes))
    block=rng.integers(2,size=(len(classes),BLOCKS))
    counts[:]=rng.binomial(SHOTS,tables[family[:,None],common[:,None],block])
    key_path=HERE/"CHAVE_INJECAO.json"
    with key_path.open("x",encoding="utf8") as f:json.dump(dict(seed=str(seed),labels=classes.tolist()),f)
    with (HERE/"DESAFIO.npz").open("xb") as f:np.savez_compressed(f,ids=ids,counts=counts)
    names=["CHAVE_INJECAO.json","DESAFIO.npz","PRE_REGISTRO.json"]
    with (HERE/"COMPROMISSO.json").open("x",encoding="utf8") as f:
        json.dump({n:hashlib.sha256((HERE/n).read_bytes()).hexdigest() for n in names},f,indent=2)

if __name__=="__main__":
    run()
