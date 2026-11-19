"""Read schemas and axes of released files, without extracting Ramsey rate estimates."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.parse import quote
import io
import json
import tempfile
import sys

sys.path.insert(0, str(Path(tempfile.gettempdir()) / "tgl_16nov_paired_xls_h5"))
import h5py
import requests
import xlrd

root = Path(__file__).resolve().parent
def fetch(url):
    response = requests.get(url, timeout=25)
    response.raise_for_status()
    return response.content

def excel_schema(data):
    book = xlrd.open_workbook(file_contents=data)
    result = []
    for sheet in book.sheets():
        header = sheet.row_values(0)
        text = [[i, j, sheet.cell_value(i, j)[:120]] for i in range(min(sheet.nrows, 9))
                for j in range(sheet.ncols) if sheet.cell_type(i, j) == xlrd.XL_CELL_TEXT]
        counts = []
        for j, name in enumerate(header):
            if not name or not isinstance(name, str):
                continue
            values = [x for x in sheet.col_values(j, start_rowx=1) if x != ""]
            counts.append(dict(name=name, n=len(values), unique=len(set(values))))
        result.append(dict(name=sheet.name, rows=sheet.nrows, columns=sheet.ncols,
                           first_labels=text, header_column_counts=counts))
    return result

def h5_schema(data):
    found = []
    with h5py.File(io.BytesIO(data), "r") as f:
        def visit(name, item):
            if isinstance(item, h5py.Dataset):
                found.append(dict(path=name, shape=list(item.shape), dtype=str(item.dtype),
                                  fields=list(item.dtype.names or ()), attrs=list(item.attrs)))
        f.visititems(visit)
    return found

def inspect(spec):
    name, url = spec
    data = fetch(url)
    parser = h5_schema if name.endswith(".h5") else excel_schema
    return dict(name=name, url=url, bytes=len(data), sha256=sha256(data).hexdigest(),
                structure=parser(data))

def main():
    article = json.loads(fetch("https://api.figshare.com/v2/articles/30173908"))
    repo = "https://api.github.com/repos/x94dai/csfq_decoherence"
    commit = json.loads(fetch(repo + "/commits/main"))["sha"]
    tree = json.loads(fetch(repo + "/git/trees/" + commit + "?recursive=1"))["tree"]
    specs = [(f["name"], f"https://ndownloader.figshare.com/files/{f['id']}") for f in article["files"]]
    specs.extend((v["path"], "https://raw.githubusercontent.com/x94dai/csfq_decoherence/" + commit
                  + "/" + quote(v["path"])) for v in tree if v["path"].startswith("Data/"))
    with ThreadPoolExecutor(6) as pool:
        records = list(pool.map(inspect, specs))
    result = dict(figshare=article["doi"], github_commit=commit, files=records,
                  schema="dataset shapes, Excel dimensions and nonempty/unique counts only")
    output = json.dumps(result, indent=2, ensure_ascii=False).encode("utf-8")
    target = root / "ESQUEMA_PUBLICO.json"
    if target.exists():
        if target.read_bytes() != output:
            raise RuntimeError("Esquema anterior divergente; preservar e revisar.")
        return
    temp = target.with_suffix(".tmp")
    temp.write_bytes(output)
    if temp.read_bytes() != output:
        raise RuntimeError("Documento temporário não confere.")
    temp.replace(target)

if __name__ == "__main__":
    main()
