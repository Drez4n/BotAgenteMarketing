"""Verifica la biblioteca y construye el buscador portátil sin dependencias externas."""
from pathlib import Path
import json,re
from urllib.parse import urlparse
root=Path(__file__).resolve().parents[1]
ref=root/'skills/consultar-agencia/references'
docs={p.name:p.read_text(encoding='utf-8') for p in ref.glob('*.md')}
routes=docs['diagnostico.md']
areas={}
for segment in routes.split('<a name="d')[1:]:
    department=segment.split(' · ',1)[1].splitlines()[0]
    for code in re.findall(r'\.md#([fcp]\d+)\)',segment.split('<a name="sectores"')[0]):
        areas.setdefault(code,[]).append(department)
anchors={k:re.findall(r'<a name="([^"]+)">',s) for k,s in docs.items()}
sources=set()
for k,s in docs.items():
    assert len(anchors[k])==len(set(anchors[k])),k
    for target in re.findall(r'\]\(([^)]+)\)',s):
        if target.startswith('https://'):
            assert urlparse(target).hostname and not urlparse(target).username
            sources.add(target)
            continue
        file,_,anchor=target.partition('#')
        assert (file or k) in docs and (not anchor or anchor in anchors[file or k]),(k,target)
cards=[]
def clean(s):
    s=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',s)
    return re.sub(r'\*\*|`','',s).strip()
for f in docs:
    for m in re.finditer(r'<a name="([fcp]\d+)"></a>\s*### ([^\n]+)\n(.*?)(?=\n<a |\n## |\Z)',docs[f],re.S):
        code,title,body=m.groups()
        kind={'f':'Ficha','p':'Plantilla','c':'Caso'}[code[0]]
        sources_here=re.findall(r'\]\((https://[^)]+)\)',body)
        if kind!='Plantilla':assert len(sources_here)==1,code
        if kind!='Caso':assert code in areas,code
        cards.append([kind,title,clean(body),sources_here[0] if sources_here else '',areas.get(code,[]),code])
for i,match in enumerate(re.finditer(r'### (K\d+ · [^\n]+)\n(.*?)(?=\n### |\Z)',docs['calculos.md'],re.S),1):
    cards.append(['Fórmula',match[1],clean(match[2]),'',[],f'k{i:02}'])
cards.sort(key=lambda c:('fcpk'.index(c[5][0]),c[5]))
assert len(set(c[-1] for c in cards))==len(cards)
summary={k:sum(c[0]==k for c in cards) for k in ('Ficha','Caso','Plantilla','Fórmula')}
print(summary,len(sources),'fuentes')
for k,n in zip(summary,[165,110,32,15]):assert summary[k]>=n
assert len(set(a for c in cards for a in c[4]))==15
template=(root/'herramientas/visor.html').read_text(encoding='utf-8')
(root/'biblioteca.html').write_text(template.replace('/*REGISTROS*/',json.dumps(cards,ensure_ascii=False).replace('<',r'\u003c')),encoding='utf-8')
