"""Reexecutar a partir da raiz do projeto com Python 3.11+. Saída nova, sem alterar a entrega de novembro."""
import csv,sys,hashlib,json,os
from pathlib import Path as P
from collections import Counter as C,defaultdict
import shutil
root=P.cwd()
sys.path.insert(0,str(root));sys.dont_write_bytecode=True
old=root/'dados/analises/integracao_capes_20261116'
src=old/'elegibilidade'
rev=root/'revisao_metodologia'
out=rev/(sys.argv[1] if len(sys.argv)>1 else 'recalculo_documental')
assert out.resolve().parent==rev.resolve() and not out.exists()
out.mkdir()
work=out/'base';work.mkdir()
def read(f,sep=','):
 with f.open(encoding='utf-8-sig',newline='') as s:return list(csv.DictReader(s,delimiter=sep))
def write(f,rows,sep=','):
 with f.open('w',newline='',encoding='utf-8-sig') as s:
  z=csv.DictWriter(s,list(rows[0]),delimiter=sep);z.writeheader();z.writerows(rows)
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
hist=rev/'validacao_79/Decisoes_79.csv'
cases={int(r['caso']):r for r in read(hist,';')}
idn={i:r['obra_id'] for i,r in cases.items()}
no={v:k for k,v in idn.items()}
assert len(no)==79 and not any(t['decisao_equipe'] for t in cases.values())
oldC={t['obra_id']:t for t in read(src/'Corpus nacional.csv')}
dec={r['obra_id']:r for r in read(src/'Registro de decisoes.csv')}
assert len(oldC)==7779 and all(oldC[k]==dec[k] for k in oldC)
pr=read(src/'Proveniencia.csv')
pairs={39:38,72:73}
unic={33,34,35,36,37,54,55,70,71}
def splitnames(s):return s.replace(' e ','; ').replace(', ','; ').split('; ')
aut={}
for i in [*unic,56,57,59,60,61,73,75]:aut[i]=splitnames(cases[i]['autoria_em_destaque'])
for i in range(27,33):aut[i]=['Gracielle Rodrigues','Lier Pires Ferreira','Roberto Mosca Junior Junior']
for i,a,b in [(7,'Maria do Socorro Barbosa Macêdo','Maria Socorro Barbosa Macedo'),(23,'Jeylla Salomé Barbosa dos Santos Lima','Jeylla Salomé Barbosa Santos Lima'),(52,'A. Viola','Arthur Magalhães Viola'),(78,'Bruno Ferreira Santos','Bruno Ferreira dos Santos')]:
 aut[i]=oldC[idn[i]]['autoria'].replace(a,b).split('; ')
aut[57]=['Yane Graziele de Aquino Silva','Maura Celia Cunha e Silva','Denilson Morais Rocha de Sousa']
assert len(aut[59])==6 and len(aut[75])==10
log=[];extra=[]
for i,x in cases.items():
 k=idn[i];r=dec[k];state=x['recomendacao']
 assert r['titulo']==x['titulo_base']
 r.update(criterio_tema='Conferência documental '+x['caso']+' · síntese da evidência',registro_evidencia=x['fonte'],trecho_evidencia=x['evidencia'])
 r['pendencias']='' if x['pendencia_equipe'].startswith('Sem decisão') else x['pendencia_equipe']
 if i in aut:r['autoria']='; '.join(aut[i])
 if i in unic:r['tipos_sustentados']='conference-abstract'
 if 27<=i<=32:r['tipos_sustentados']='entrevista'
 if i in (78,79,47):r.update(anos_publicacao='2005' if i==47 else '2016',datas_publicacao='2005' if i==47 else '2016')
 if i in (46,67,74,75,77):r['datas_publicacao']={46:'2020-07',67:'2022-07',74:'2026-07',75:'2026-07',77:'2020'}[i]
 if i in range(40,46) or i in range(62,66):r.update(datas_publicacao='2026',suporte_temporal='ano sem confirmação até o corte')
 if i==47:r['suporte_temporal']='fora do período'
 if i==52 or i==53:r['tipos_sustentados']='contribuição em evento a confirmar'
 if i==43:r['autoria']=r['autoria'].replace('Mazur','Mazu')
 if i in [50,58,62]:r['autoria']=''
 if i==73:r['datas_publicacao']='2015'
 
 if state=='Excluir':r['decisao']='excluída na conferência documental'
 elif state=='Consolidar':r.update(decisao='incorporada em '+idn[pairs[i]],estado_identidade_integracao='registro absorvido')
 elif state!='Manter':r['decisao']='em conferência · '+state
 if i in pairs.values():
  j=next(j for j,q in pairs.items() if q==i);q=oldC[idn[j]]
  for key in ['ids_anteriores','ids_openalex']:r[key]+=';'+q[key]
  r['registros_origem']=str(int(r['registros_origem'])+int(q['registros_origem']))
  r['estado_identidade_integracao']='consolidação documental com '+idn[j]
 related=idn[pairs[i]] if i in pairs else k
 role='Karina de Oliveira (orientação)' if i in unic else {50:'Frederico Celestino Barbosa (ficha catalográfica)',58:'Neyla Cristiane Rodrigues de Oliveira e Letícia Sousa dos Santos (organização)',62:'Plínio Ferreira Pires (ficha catalográfica)'}.get(i,'')
 ed='2023' if 27<=i<=32 else ('2015' if i in [54,70,71] else '2016') if i in unic else '2016' if i in [78,79] else ''
 el='2024-07-10' if 27<=i<=32 else ('2018-02-28' if ed=='2015' else '2017-12-18') if i in unic else '2016-07-04' if i in [78,79] else ''
 if i==34:r['datas_publicacao']='2016'
 if i==76:r['pendencias']=x['pendencia_equipe']
 log.append({**x,'decisao_aplicada':r['decisao'],'id_destino':related,'ano_aplicado':r['anos_publicacao'],'data_aplicada':r['datas_publicacao'],'ano_edicao':ed,'data_eletronica':el,'tipo_aplicado':r['tipos_sustentados'],'assinaturas_aplicadas':r['autoria'],'outros_creditos':role,'vinculo_suplementar_nao_contado':'UEG' if i in (68,69) else '','paginas_confirmadas':{78:'4–10',79:'11–24'}.get(i,''),'titulo_paralelo':cases[72]['titulo_base'] if i==73 else '','doi_alternativo':cases[39]['doi_base'] if i==38 else ''})
 for key,v in r.items():
  if oldC[k][key]!=v:extra.append(dict(caso=i,obra_id=k,campo=key,antes=oldC[k][key],depois=v,motivo=x['correcao_recomendada'],fonte=x['fonte']))
for t in pr:
 i=no.get(t['obra_id'])
 if i in pairs:
  t['obra_id_anterior']=idn[i];t['obra_id']=idn[pairs[i]];t['estado_identidade']='incorporada na conferência documental'
corpus=[dec[k] for k in oldC if dec[k]['decisao']=='incluída']
hold=[dec[k] for k in oldC if dec[k]['decisao'].startswith('em conferência')]
assert len(corpus)==7741 and len(hold)==21 and len(pr)==14423
write(work/'Corpus nacional.csv',corpus)
write(work/'Pendentes 21.csv',hold)
write(work/'Registro de decisoes.csv',list(dec.values()))
write(work/'Proveniencia.csv',pr)
write(out/'Historico 79.csv',log,';')
write(out/'Alteracoes por campo.csv',extra,';')
write(work/'Base de trabalho.csv',[dec[k] for k in oldC])
if P(__file__).resolve()!=(out/'recalcular.py').resolve():shutil.copyfile(__file__,out/'recalcular.py')
# Reutilizar o cálculo do projeto em ambiente isolado. A camada de correção atua depois da leitura dos dados brutos.
import copy,inspect
from scripts import produzir_indicadores_marco4 as eng
source=inspect.getsource(eng.main)
def correct(raw):
 for i in aut:
  if cases[i]['recomendacao']!='Manter':continue
  k=cases[i]['openalex'];au=raw[k]['authorships'];new=[]
  for j,n in enumerate(aut[i]):
   found=next((a for a in au if (a.get('author',{}).get('display_name') or '').casefold()==n.casefold()),None)
   if found:entry=copy.deepcopy(found)
   else:
    entry={'author':{},'institutions':[]}
    if i in [7,23] or (i==73 and j==2):
     entry=copy.deepcopy(au[j if i!=73 else 1]);entry['author']={}
   entry['author']['display_name']=n
   new.append(entry)
  raw[k]['authorships']=new
def primary(gid,records):
 i=no.get(gid)
 if i in (38,73):return [x for x in records if x['id']==cases[i]['openalex']]
 return records
source=source.replace("counts=Counter(r[key] for r in rows if r['escopo']==scope)", "counts=Counter(r[key] for r in rows if r['escopo']==scope)\n            campo_n=len({r['obra_id'] for r in rows if r['escopo']==scope})").replace("'obras_com_campo':len({r['obra_id'] for r in rows if r['escopo']==scope})","'obras_com_campo':campo_n")
source=source.replace('    orcids=defaultdict(set)','    correct(raw)\n    orcids=defaultdict(set)').replace('w=max(records,key=', 'w=max(primary(gid,records),key=')
assert 'correct(raw)' in source and 'primary(gid,records)' in source
manifest=dict(diretorio_nacional=str(work.relative_to(root)),diretorio_regional=str(src.relative_to(root)),diretorio_indicadores_proposto=str((out/'indicadores').relative_to(root)),protocolo_adendo='Protocolo de busca bibliométrica - v1.4 integração CAPES.md',script=digest(P(__file__)),motor=digest(P(eng.__file__)),decisoes=digest(hist),insumos={str((src/f).relative_to(root)):digest(src/f) for f in ['Corpus nacional.csv','Registro de decisoes.csv','Proveniencia.csv']})
mf=out/'Manifesto.json';mf.write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf8')
dest=out/'indicadores'
ns=dict(vars(eng),correct=correct,primary=primary,M2=work,M3=src,MANIFEST=mf,RUN=manifest,OUT=dest)
exec(compile(source,'producao_de_indicadores','exec'),ns)
exec(inspect.getsource(eng.save),ns)
ns['main']()

import math
def ind(s):return [r for r in read(dest/(s+'.csv')) if r.get('escopo','nacional')=='nacional']
units=ind('Obras dos indicadores');N=len(units)
ids={r['obra_id'] for r in units}
assert ids=={r['obra_id'] for r in corpus} and len(ids)==N==7741
assert all(dec[k]==v for k,v in oldC.items() if k not in no)
assert set(ids).isdisjoint({idn[i] for i in [39,72]}) and N+len(hold)+15+2==len(oldC)
assert len({r['registro'] for r in pr})==len(pr)
assert C(r['obra_id'] for r in pr if r['obra_id'] in ids)==C({r['obra_id']:int(r['registros_origem']) for r in corpus})
for key in ('Creditos de autoria','Creditos institucionais','Creditos geograficos'):
 by=defaultdict(float)
 for row in ind(key):
  assert row['obra_id'] in ids
  by[row['obra_id']]+=float(row['peso_fracionario'])
 assert all(math.isclose(v,1.0) for v in by.values())
counts=C(r['obra_id'] for r in ind('Creditos de autoria'))
assert all(int(t['autores_observados'])==counts[t['obra_id']] for t in units)
assert [counts[idn[i]] for i in (36,59,73,75,78)]==[1,6,4,10,2]
assert sum(int(t['obras_com_ano_univoco']) for t in ind('Evolucao nacional'))==N
assert sum(int(t['obras']) for t in ind('Tipos documentais nacional'))==N
assert sum(int(t['obras']) for t in ind('Coautoria nacional'))==N
assert sum(int(t['obras']) for t in ind('Tematicas OpenAlex nacional'))==sum(t['topico_disponivel']=='Sim' for t in units)
assert all(j['ano_serie']=='2016' for j in units if no.get(j['obra_id']) in (78,79))
assert len(ind('Correspondencia Goias Brasil'))==97
region=[r for r in read(dest/'Obras dos indicadores.csv') if r['escopo']=='goiano']
assert region==[r for r in read(old/'indicadores/Obras dos indicadores.csv') if r['escopo']=='goiano']
go=set(r['instituicao_id'] for r in ind('Creditos institucionais') if r['afiliacao_goiana']=='Sim')
write(dest/'Instituicoes goianas no nacional.csv',[r for r in ind('Instituicoes nacional') if r['identificador'] in go])
ss=defaultdict(set)
for r in pr:
 if r['obra_id'] in ids:ss[r['obra_id']].add(r['fonte'])
assert set(ss)==ids
F=sorted({s for t in ss.values() for s in t})
write(dest/'Sobreposicao fontes corpus elegivel.csv',[dict(fonte_a=f,fonte_b=g,obras_compartilhadas=sum(f in t and g in t for t in ss.values()),denominador_corpus=N) for f in F for g in F])
write(dest/'Combinacoes exclusivas de fontes.csv',[dict(fontes=k,obras=v,denominador_corpus=N) for k,v in sorted(C(';'.join(sorted(s)) for s in ss.values()).items())])
portal=read(old/'indicadores/Cobertura CAPES por registro.csv')
for r in portal:
 k=r['obra_id']
 if k in no:
  r['estado_nacional']=dec[k]['decisao'];r['incluida_no_corpus']='Sim' if k in ids else 'Não'
write(dest/'Cobertura CAPES por registro.csv',portal)
assert len({r['obra_id'] for r in portal if r['incluida_no_corpus']=='Sim'})==508 and sum(r['incluida_no_corpus']=='Sim' for r in portal)==519
periods=[(2007,2011),(2012,2017),(2018,2023),(2024,2026)]
annual=C(t['ano_serie'] for t in units)
grp=[(str(l)+'–'+str(h),sum(annual[str(y)] for y in range(l,h+1))) for l,h in periods]+[('Ano divergente',annual['divergente'])]
assert sum(v for k,v in grp)==N
write(dest/'Periodos nacionais.csv',[dict(periodo=k,obras=v,percentual=100*v/N) for k,v in grp])
def measures(U):
 cnt=lambda var,value:sum(t[var]==value for t in U)
 recent=[r for r in U if all(int(y)>=2020 for y in r['anos_publicacao'].split(';'))]
 return {'Obras':len(U),'Ano unívoco':len(U)-cnt('ano_serie','divergente'),'Artigos':cnt('tipo_indicador','artigo'),'Capítulos':cnt('tipo_indicador','capítulo'),'Resumos em anais':cnt('tipo_indicador','resumo em anais'),'Coautoria':cnt('coautoria_observada','Sim'),'Autoria única':cnt('coautoria_observada','Não'),'Com autoria':sum(int(t['autores_observados'])>0 for t in U),'Créditos pessoais':sum(int(t['autores_observados']) for t in U),'Com instituição':sum(int(t['instituicoes_mapeadas'])>0 for t in U),'Afiliação conhecida':cnt('cobertura_afiliacao','conhecida'),'Afiliação parcial':cnt('cobertura_afiliacao','parcial'),'Afiliação desconhecida':cnt('cobertura_afiliacao','desconhecida'),'Com tópico':cnt('topico_disponivel','Sim'),'Goiás':cnt('afiliacao_goias_observada','Sim'),'Obras de 2020 ao corte':len(recent),'Goiás de 2020 ao corte':sum(t['afiliacao_goias_observada']=='Sim' for t in recent),**{str(y):cnt('ano_serie',str(y)) for y in range(2007,2027)}}
before=[t for t in read(old/'indicadores/Obras dos indicadores.csv') if t['escopo']=='nacional']
a1=measures(before);a2=measures(units)
write(dest/'Antes e depois.csv',[dict(medida=k,base_16_11=a1[k],recalculo=a2[k],variacao=a2[k]-a1[k]) for k in a1],';')
print(a2,grp)
print('Nomes',C(t['identidade'] for t in ind('Creditos de autoria')))
for j in ['Tipos documentais','Geografia pais','Tematicas OpenAlex','Autorias','Instituicoes']:
 print(j,[(t.get('categoria',t.get('nome')),t.get('obras',t.get('obras_contagem_integral'))) for t in ind(j+' nacional')[:9]])
print(C(f for S in ss.values() for f in S))
print('Conferências concluídas.')



assert set(t['obra_id'] for t in units if t['obra_id'] not in no)==set(t['obra_id'] for t in before if t['obra_id'] not in no)
prev={t['obra_id']:t for t in before}
assert all(prev[t['obra_id']]==t for t in units if t['obra_id'] not in no)
write(dest/'Controle de fontes.csv',[dict(fonte=f,ocorrencias=sum(t['fonte']==f for t in pr),obras_incluidas=sum(f in S for S in ss.values())) for f in F])
assert all(digest(root/k)==v for k,v in manifest['insumos'].items())
for r in ind('Creditos de autoria'):
 if r['obra_id'] in no and r['autor_id'].startswith('nome:'): assert r['nome'] in dec[r['obra_id']]['autoria'] or no[r['obra_id']] not in aut
