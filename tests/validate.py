"""Ejecutar con python3 tests/validate.py desde el repositorio."""
import csv,hashlib,re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(name):
    with (root/'data/metadata'/name).open(encoding='utf8') as f:
        return list(csv.DictReader(f))
rows=read('resources.csv')
assert len(rows)==43 and len(set(r['resource_id'] for r in rows))==43
ids={r['resource_id']+'@'+r['version'] for r in rows}
for r in rows:
    assert None not in r and None not in r.values()
    if r['origin']=='real':
        assert r['simulation']=='false' and r['url'].startswith('https://') and not r['path']
        continue
    p=root/r['path']
    assert r['simulation']=='true' and r['organization']=='DELVAC'
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    assert 'sin relación con ninguna empresa del sector eléctrico' in p.read_text(encoding='utf8')
    if r['origin']=='experimental':
        assert r['parent_id'] in ids
ss=read('delvac_substations.csv')
assert len(set(r['id'] for r in ss))==12
assert [sum(int(r[k]) for r in ss) for k in ('feeders','transformers','service_points')]==[64,4500,185000]
for p in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
        assert link.startswith('https://') or (p.parent/link).exists(), (p,link)
print('OK · Inventario, huellas, referencias, avisos, subestaciones y enlaces internos')
