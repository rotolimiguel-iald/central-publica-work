"""Prepara os derivados locais da rodada selada. Executar com Python -B."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
MISSION = ROOT.parent
WORK = MISSION.parent
OLD = WORK / "iald_v416_20261201"
RUN = Path("C:/t/k417/rodada")
CHAIN = WORK / "cadeia_de_selo/v417"
REF = MISSION / "SESSION_REFERENCE.json"

def raw_json(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()

def read(path):
    return json.loads(path.read_bytes())

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def pin(path):
    data = path.read_bytes()
    return dict(path=str(path), bytes=len(data), sha256=digest(data))

def save(name, value):
    target = ROOT / name
    data = raw_json(value)
    if target.exists():
        if target.read_bytes() != data:
            raise ValueError("Saída existente diverge: " + name)
    else:
        with NamedTemporaryFile(dir=ROOT, delete=False) as f:
            f.write(data)
        temp = Path(f.name)
        assert temp.read_bytes() == data
        temp.rename(target)
    return pin(target)

def mission(operation, **params):
    proc = subprocess.run([sys.executable, "-B", "-X", "utf8", "C:/IALD/MEMORIA_IALD/mission_cli.py"],
                          input=raw_json(dict(reference=str(REF), operation=operation, **params)),
                          capture_output=True, check=True)
    reply = json.loads(proc.stdout)
    assert reply["ok"]
    return reply["result"]

class ArchiveReader:
    def check(self):
        return self.identity

    def execute_tool(self, name, args):
        assert name == "fetch_tgl"
        return self.fetch(**args)

    def fetch(self,id,offset=0,max_chars=4000):
        unit=next((u for u in self._units if u['id']==id),None)
        if unit:
            doc=self._documents[unit['document_id']]; text=unit['text']; sha=unit['sha256']
        elif id in self._documents:
            doc=self._documents[id]; text=doc['text']; sha=doc['sha256']
        else: raise ValueError('Unknown source or unit; search first')
        offset=int(offset); count=int(max_chars)
        if not 0<=offset<=len(text) or not 1<=count<=50000: raise ValueError('Invalid source page')
        end=min(len(text),offset+count)
        return {'status':'OK','identity':dict(self.identity),'id':id,'sha256':sha,
                'document_sha256':doc['sha256'],'url':doc.get('url'),'text':text[offset:end],
                'offset':offset,'offset_unit':'UNICODE_CODE_POINTS','next_offset':end if end<len(text) else None,
                'total_chars':len(text),'whole_unit':offset==0 and end==len(text),
                'line_start':text.count('\n',0,offset)+1,'line_end':text.count('\n',0,end)+1,
                'notice':'A page is partial; preserve all hypotheses, statutes and linked limits before concluding.'}
    
def roundtrip(snap,ident,expected):
    sha=hashlib.sha256()
    offset=pages=size=0
    while True:
        page=snap.execute_tool("fetch_tgl",{"id":ident,"offset":offset,"max_chars":50000})
        assert page["offset"]==offset and page["identity"]==snap.check() and page["sha256"]==expected
        raw=page["text"].encode()
        pages+=1
        size+=len(raw)
        sha.update(raw)
        if page["next_offset"] is None:
            break
        assert page["next_offset"]>offset
        offset=page["next_offset"]
    assert sha.hexdigest()==expected
    return {"id":ident,"bytes":size,"pages":pages,"sha256":expected}

def main():
    assert __debug__ and ROOT == Path(r"C:\IALD\Central de Patentes\work\iald_v417_20261214\builder")
    proj = mission("project")
    task, = [t for t in proj["projection"]["active"] if t["id"] == "app"]
    assert task["lease"]["owner"] == "codex-app-bancada-v417-01a094df"
    check = mission("check", task_id="app", actor=dict(id=task["lease"]["owner"],kind="agent"),
                    lease_id=task["lease"]["id"], expected_revision=proj["receipt"]["revision"],
                    projection_sha256=proj["projection_sha256"])
    assert check["ready"]
    baseline = read(MISSION / "BASELINE.json")
    program, seal_file, result_file = [RUN / n for n in ("um.py","um_absoluto_selo.json","um_absoluto.json")]
    program_pin, seal_pin = pin(program), pin(seal_file)
    assert program_pin["sha256"] == baseline["fonte"]["sha256"]
    seal_bytes, result_bytes = seal_file.read_bytes(), result_file.read_bytes()
    assert digest(seal_bytes) == seal_pin["sha256"] == baseline["selo"]["sha256"]
    seal, core = json.loads(seal_bytes), json.loads(result_bytes)["core"]
    assert seal["um_version"] == "v417"
    records = {}
    for key, summary in seal["registros_v417"].items():
        source = core[key]
        assert source["all_verified"] and summary["all_verified"] and summary["verdict"] == source["verdict"]
        records[key] = {field:source[field] for field in ("verdict","estatuto","limites","diz","nao_diz")}
    assert len(records) == 5
    library = seal["third_party_v417"]
    assert library["library"] == "CLRS-Lean" and all(core["third_party_v417"][k] == v for k,v in library.items())
    records["third_party_v417"] = library
    records["producao_de_z_v417"] = {"polynomial_bound":core["producao_de_z_v417"]["polynomial_bound"]}
    h0 = core["h0dn_bg1_v411"]
    records["h0dn_bg1_v411"] = {k:h0[k] for k in ("obrigatorias_pt","obrigatorias_en","ressalvas_secao8","o_que_o_teste_nao_decide")}
    assert len(records["h0dn_bg1_v411"]["ressalvas_secao8"]) == 7 and len(h0["o_que_o_teste_nao_decide"]) == 5
    records["gate"] = {k:seal[k] for k in ("qg_closure_verdict","qg_closure_verdict_four_degrees")}
    encoded = raw_json(records)
    for needle in (b":\\",b"C:/",b"BEGIN PRIVATE KEY",b".env",b"@"):
        assert needle.lower() not in encoded.lower(), "Campo selecionado requer triagem"
    identity = dict(release="v417",source_sha256=program_pin["sha256"],seal_sha256=seal_pin["sha256"],scope="PREPARACAO_LOCAL")
    app = save("APP_QUALIFICADORES.json",dict(identity=identity,records=records))
    reader = ArchiveReader()
    reader.identity, reader._units, reader._documents = identity, [], {}
    for key,value in read(ROOT / "APP_QUALIFICADORES.json")["records"].items():
        data = raw_json(value)
        reader._documents[key] = dict(text=data.decode(),sha256=digest(data))
    recovered = [roundtrip(reader,k,d["sha256"]) for k,d in reader._documents.items()]
    jev = save("JEV_CONTEXTO_PARCIAL.json",dict(identity=identity,qualifiers_sha256=app["sha256"],
               native_fetch_ids=[i["id"] for i in recovered],required_context=records,
               status="INSUMO_DO_CONTRATO_FINAL"))
    r2 = read(OLD / "r2/PLAN.json")
    for f in r2["files"]:
        p = OLD / "r2/files" / Path(f["source"]).name
        assert pin(p)["sha256"] == f["after"]
    scope = "Paginação dos nove registros selecionados com fetch arquivado e roundtrip v416. Integração nativa, busca e admissão do pacote completo pendentes."
    verification = save("VERIFICACAO.json", dict(preflight=check,inputs=[program_pin,seal_pin,
        dict(path=str(result_file),bytes=len(result_bytes),sha256=digest(result_bytes)),pin(MISSION / "BASELINE.json")],
        r2_plan=pin(OLD / "r2/PLAN.json"),r2_identity=r2["identity"],r2_roles=r2["roles"],
        reader=pin(WORK / "iald_v410_20261111/app/R4/runtime/iald_science_snapshot.py"),
        verifier=pin(OLD / "builder/verify.py"),recovery=recovered,scope=scope))
    receipt=save("BUILDER_DELIVERY.json",dict(status="PREPARACAO_OFFLINE_PARCIAL",app=app,jev=jev,
        verification=verification,script=pin(Path(__file__)),official_receipts_in_mission={n:(MISSION/n).is_file() for n in
        ("PUBLICACAO_CONFERIDA.json","CUSTODIA_CONFERIDA.json")},baseline_custody_step=baseline["etapa"],
        pendencias=["Custódia e commit oficiais com os blobs públicos conferidos e cópias admitidas para staging.",
        "Gerar manifesto, unidades, prefixos completos e contrato JEV final pelo pipeline oficial; ligar cada unidade à URL imutável e aos limites.",
        "Conferir atribuição CLRS-Lean e tratamento de redistribuição: o selo declara ausência de arquivo de licença na árvore. Este derivado inclui apenas metadados.",
        "Verificar documentos/unidades pela busca e paginação no leitor nativo final, inclusive H0DN, baselines v416 e os papéis R2 no catálogo.",
        "Admissão dos payloads finais por modelo, revisão independente e autorização operacional aplicável antes da ativação."],
        operacoes_externas=0,ativado=False))
    print(receipt["sha256"],len(recovered))

if __name__ == "__main__":
    main()
