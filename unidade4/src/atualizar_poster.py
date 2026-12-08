from pathlib import Path
import json,csv,shutil,zipfile,hashlib

root=Path(__file__).resolve().parents[2];u=root/'unidade4';r=u/'resultados';site=root/'docs';a=site/'arquivos';a.mkdir(exist_ok=True)
def load(n):return json.loads((r/n).read_text())
shutil.copy2(r/'publicacao.json',a/'publicacao.json')
rows=list(csv.DictReader(open(r/'metricas_por_consulta.csv')))
for row in rows:
 row['rank']=int(row['rank']) if row['rank'] else None
data={'audit':load('auditoria.json'),'metrics':load('metricas.json'),'byType':load('metricas_por_tipo.json'),
 'queries':json.loads((u/'dados/consultas.json').read_text()),'perQuery':rows,
 'generations':load('geracoes.json'),'reviews':load('avaliacao_geracao.json'),'generationSummary':load('resumo_geracao.json')}
improved=load('rag_final/geracoes.json')
reviews_improved={x['query_id']:x for x in load('rag_final/avaliacao.json')}
for row in improved:row['review']=reviews_improved[row['query_id']]
data['ragImproved']={'rows':improved,'summary':load('rag_final/resumo.json')}
for folder in ['rag_v2','rag_v3','rag_v4','rag_final']:
 shutil.copytree(r/folder,a/folder,dirs_exist_ok=True)
for name in ['PLN_Unidade4_RAG_Melhorado_Executado.ipynb']:
 shutil.copy2(u/'notebooks'/name,a/name)
(site/'assets/resultados.js').write_text('window.PLN_RESULTS = '+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+';\n')
for n in ['metricas_por_consulta.csv','ranking_top5.csv','avaliacao_geracao.csv','geracoes.json','execucao.json','metricas.json']:
 shutil.copy2(r/n,a/n)
for n in ['DECLARACAO_IA.md','PROMPTS.md','ANALISE.md','TECNOLOGIAS.md','SUBMISSAO.md','RAG_MELHORADO.md','POSTAGEM_FORUM.txt']:
 shutil.copy2(u/'documentacao'/n,a/n)
shutil.copy2(root/'README.md',a/'README.md')
notebook=u/'notebooks/PLN_Unidade4_Executado.ipynb'
if notebook.exists():shutil.copy2(notebook,a/notebook.name)
if (r/'graficos').exists():shutil.copytree(r/'graficos',site/'assets/graficos',dirs_exist_ok=True)
with zipfile.ZipFile(a/'experimento_unidade4.zip','w',zipfile.ZIP_DEFLATED) as z:
 z.write(root/'README.md','README.md')
 z.writestr('LEIA_ME.txt','Este arquivo contém código e evidências em unidade4/. O site completo docs/ está no pacote principal. No README, os links para docs/ exigem esse pacote. Para executar: python unidade4/src/experimento.py, após instalar unidade4/requirements.txt. A revisão factual deve ser refeita se a inferência mudar.\n')
 for p in sorted(u.rglob('*')):
  if p.is_file() and '__pycache__' not in str(p) and '.ipynb_checkpoints' not in str(p):z.write(p,p.relative_to(root))
print('Site montado com resultados reais e materiais para download.')
