from pathlib import Path
import csv,json,re,math
base=Path(__file__).resolve().parent
def read(p):return (base/p).read_text(encoding="utf-8-sig")
q=json.loads(read('resultats.json'))
d=list(csv.reader(read('europe.csv').splitlines()))[1:]
assert len(d)==27
assert abs(q['pearson']-.758934457)<1e-7
assert abs(q['ajuste']['coeff'][1]-1.12847)<1e-4
assert q['ajuste']['IC95'][0]<0<q['ajuste']['IC95'][1]
assert q['test_2026']['table']==[[3,3],[1,20]]
assert len(list(csv.reader(read('diagnostic.csv').splitlines(),delimiter=';')))==28
assert json.loads(re.search('const D=(.*?), \\$=',read('Tableau-IA.html')).group(1))==[a[:2]+list(map(float,a[2:])) for a in d]
model=json.loads(read('PowerBI/Europe.SemanticModel/model.bim'))['model']['tables'][0]
m=read('PowerBI/Lecture.m').strip()
assert m=='\n'.join(model['partitions'][0]['source']['expression'])
for a in d:assert '{"'+a[0]+'", "'+a[1]+'", '+', '.join(a[2:])+'}' in m
assert len(model['measures'])==10
assert len(list((base/'PowerBI').rglob('visual.json')))==8
for z in model['measures']:assert z['name']+' = '+'\n'.join(z['expression']) in read('PowerBI/Mesures.dax')
print('27 pays, 3 supports concordants, seuils et régressions vérifiés, 8 visuels et 10 mesures.')
