import argparse, pathlib, requests
p=argparse.ArgumentParser(); p.add_argument('competencia'); a=p.parse_args(); c=a.competencia; ano=c[:4]; mes=int(c[4:]); out=pathlib.Path('data/raw'); out.mkdir(parents=True,exist_ok=True)
def get(url,**kw):
 r=requests.get(url,timeout=300,**kw); r.raise_for_status(); return r
slug='beneficios-concedidos-plano-de-dados-abertos-jun-2023-a-jun-2025'
month='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()[mes-1]
obj=get('https://dadosabertos.inss.gov.br/api/3/action/package_show',params={'id':slug}).json(); assert obj['success']
rr=[r for r in obj['result']['resources'] if month+' '+ano in r['name'].lower() and r['format'].upper() in ('CSV','XLSX')]; assert len(rr)==1
r=rr[0]; (out/f"inss_{c}.{r['format'].lower()}").write_bytes(get(r['url']).content)
for name,url in [('ibge_estados.json','https://servicodados.ibge.gov.br/api/v1/localidades/estados'),(f'ibge_populacao_{ano}.json',f'https://apisidra.ibge.gov.br/values/t/6579/n3/all/v/9324/p/{ano}')]:
 response=get(url); payload=response.json(); assert len(payload)==(27 if name=='ibge_estados.json' else 28); (out/name).write_bytes(response.content)
print(out.resolve())
