"""UE-27. Exécuter avec Python 3, NumPy et SciPy. Aucune connexion requise."""
from pathlib import Path
import csv, json
from itertools import combinations
import numpy as np
from scipy import stats
base=Path(__file__).resolve().parent
rows=list(csv.DictReader((base/'europe.csv').open(encoding='utf-8-sig')))
codes=np.array([r['code'] for r in rows])
assert set(codes)==set("AT BE BG HR CY CZ DK EE FI FR DE EL HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()) and len(rows)==27
x,a,y,h,g=np.array([[float(r[k]) for k in ('rd24','ia24','ia25','rd25_ge3','ia26_gt50')] for r in rows]).T
assert np.isfinite([x,a,y,h,g]).all() and (x>0).all() and (x<100).all()
assert min(a.min(),y.min())>=0 and max(a.max(),y.max())<=100
assert set(h)==set(g)=={0,1} and h.sum()==6 and g.sum()==4
def fit(Y,*cols):
    X=np.column_stack([np.ones(len(Y)),*cols])
    inv=np.linalg.inv(X.T@X)
    b=np.linalg.lstsq(X,Y,rcond=None)[0]
    e=Y-X@b
    leverage=np.sum((X@inv)*X,axis=1)
    # Variance sandwich HC3 et quantile de Student, approximation en petit échantillon
    V=inv@(X.T@(((e/(1-leverage))**2)[:,None]*X))@inv
    se=np.sqrt(np.diag(V))
    df=len(Y)-X.shape[1]
    d=stats.t.ppf(.975,df)*se
    return dict(n=len(Y),coeff=b.tolist(),r2=1-e@e/np.sum((Y-Y.mean())**2),IC95=[float(b[1]-d[1]),float(b[1]+d[1])],
        p=2*stats.t.sf(abs(b[1]/se[1]),df),se=se.tolist(),rmse_loo=np.sqrt(np.mean((e/(1-leverage))**2)))
u=fit(y,x)
assert np.allclose(u['coeff'][1],stats.linregress(x,y).slope)
results={'brut':u, 'variation':fit(y-a,x),'ajuste':fit(y,x,a),'niveau_initial_seul':fit(y,a),
         'pearson':np.corrcoef(x,y)[0,1],'spearman':stats.spearmanr(x,y).statistic,'correlation_rd_ia24':np.corrcoef(x,a)[0,1]}
for titre,exclus in [('sans_Pays_Bas',['NL']),('hors_drapeaux',['AT','BE','HU','NL']),('sans_nordiques',['SE','FI','DK'])]:
    ix=~np.isin(codes,exclus)
    results[titre]=[fit(y[ix],x[ix]),fit(y[ix],x[ix],a[ix])]
loo=[]
for code in codes:
    i=codes!=code
    loo.append([code,fit(y[i],x[i])['coeff'][1],fit(y[i],x[i],a[i])['coeff'][1]])
for k in (1,2):
    results['retrait_un_pays_'+str(k)]=[op(loo,key=lambda t:t[k]) for op in (min,max)]
table=[[int(g[h==j].sum()),int((1-g[h==j]).sum())] for j in (1,0)]
results['test_2026']={'table':table,'fisher_bilateral':float(stats.fisher_exact(table)[1])}
# Autre indicateur, ordre de la R&D exécutée par les entreprises, figure 4 Eurostat
ordre='SE BE AT FI DE DK NL SI FR IE EE CZ PT HU PL EL ES HR IT SK BG LU LT MT LV CY RO'.split()
assert set(ordre)==set(codes)
results['rang_entreprises_spearman']=stats.spearmanr([27-ordre.index(c) for c in codes],y).statistic
results['groupes']=dict((str(j),np.mean(y[h==j])) for j in (0,1))
(base/'resultats.json').write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding='utf-8')
with (base/'diagnostic.csv').open('w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f,delimiter=';')
    w.writerow(['Pays','R&D 2024 en % du PIB','IA 2024 en %','IA 2025 en %','Variation en points','Valeur ajustée modèle simple','Résidu en points','Pente simple sans ce pays','Pente ajustée sans ce pays'])
    for r,xx,aa,yy,(_,s,t) in zip(rows,x,a,y,loo):
        pred=u['coeff'][0]+u['coeff'][1]*xx
        w.writerow([r['pays']]+[str(round(float(z),4)).replace('.',',') for z in [xx,aa,yy,yy-aa,pred,yy-pred,s,t]])
print(json.dumps(results,ensure_ascii=False,default=float))

