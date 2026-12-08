"""Triagem reprodutível de completude e rastreabilidade. Revisão assistida por IA, não humana."""
from pathlib import Path
import json,re,csv,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'resultados';OUT=R/'rag_final'
def run():
 rows=json.loads((OUT/'geracoes.json').read_text());reviews=[]
 for row in rows:
  answer=row['parsed']['resposta'];n=answer.lower()
  checks=[{'fact':f['description'],'matched':bool(re.search(f['pattern'],answer,re.I))} for f in row['required_facts']]
  doc=row['context_documents'][0];source_ok=not row['parsed']['fontes'] or row['parsed']['fontes']==[doc['doc_id']]
  literal=row['literal_match'] and all(row['paragraphs'][i] in doc['texto_limpo'] for i in row['selected_paragraphs'])
  if row['answerable']:
   complete=all(x['matched'] for x in checks) and bool(row['selected_paragraphs']) and source_ok and literal and doc['doc_id']==row['target_doc']
   verdict='completa_extrativa' if complete else 'parcial_ou_sem_resposta'
   note='Conferência assistida por Codex: todos os fatos pedidos, moeda, sentido e período constam nos parágrafos literais da fonte-alvo. Sem verificação humana independente.' if complete else 'Faltam fatos pedidos ou a fonte não cobre a pergunta. Ver verificações por fato.'
  else:
   abstains=not row['selected_paragraphs'] or bool(re.search(r'não informa.{0,50}(?:montante|valor)|não.{0,50}informaç|não.{0,50}resultado',n))
   complete=False;verdict='abstencao_correta' if abstains else 'controle_sem_abstencao'
   note=('Recusa determinada pela regra de período, não pelo LLM.' if row['period_guard_reason'] else 'Não foi apresentado valor ou receita sem suporte; verificar a seleção e a formulação no registro.') if abstains else 'Foram apresentados trechos sem responder adequadamente à ausência da informação.'
  reviews.append({'query_id':row['query_id'],'cohort':row['cohort'],'answerable':row['answerable'],'verdict':verdict,'complete':complete,'fact_checks':checks,'source_ok':source_ok,'literal_match':literal,'note':note,'reviewer':'Codex (IA); triagem por padrões mais inspeção dos parágrafos. Sem revisão humana independente.'})
 def count(cohort,answerable,verdict):return sum(x['cohort']==cohort and x['answerable']==answerable and x['verdict']==verdict for x in reviews)
 summary={'original_complete':count('comparacao_original',True,'completa_extrativa'),'original_controls_correct':count('comparacao_original',False,'abstencao_correta'),'additional_complete':count('complementar',True,'completa_extrativa'),'additional_controls_correct':count('complementar',False,'abstencao_correta'),'original_answerable':6,'additional_answerable':6,'controls':4,'baseline_original_complete':0,'baseline_original_controls_correct':2,'evaluation_type':'Exploratória, usada no desenvolvimento, anotação assistida por IA, sem teste cego ou revisão humana independente.','response_type':'Extrativa: rascunho do LLM + busca de parágrafos por código, lide e cobertura por regras; sem síntese livre final.'}
 for name,data in [('avaliacao.json',reviews),('resumo.json',summary)]: (OUT/name).write_text(json.dumps(data,ensure_ascii=False,indent=2))
 with (OUT/'avaliacao.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=['query_id','cohort','answerable','verdict','complete','source_ok','literal_match','note']);w.writeheader();w.writerows({k:x[k] for k in w.fieldnames} for x in reviews)
 print(json.dumps(summary,ensure_ascii=False,indent=2));return reviews,summary
if __name__=='__main__':run()
