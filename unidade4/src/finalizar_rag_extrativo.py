"""RAG com verificação extrativa sobre a execução completa v3.
Reutiliza o rascunho real do Qwen e busca evidências na notícia; não chama modelo de novo.
O texto final é literal. A avaliação não é entrada do finalizador.
"""
from pathlib import Path
from datetime import datetime,timezone
import json,re,hashlib
from sklearn.feature_extraction.text import TfidfVectorizer
from experimento_rag_v3 import norm
from experimento_rag_v4 import choose_doc
from completar_evidencias_rag import complement
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'resultados';OUT=R/'rag_final'
def is_explicit_refusal(text):
 return bool(re.match(r'^nao (?:ha informac|(?:e )?informa|(?:foi )?informad|contem)',norm(text).strip()))

def finalize(question,ranking,docs,draft):
 assert not set(draft).intersection({'expected_answer','required_facts','target_doc','answerable'}),'Rótulos não entram no finalizador'
 doc,rule=choose_doc(question,ranking,docs)
 paragraphs={f'P{i:02d}':p.strip() for i,p in enumerate(doc['texto_limpo'].splitlines(),1) if p.strip()}
 answer=draft['parsed']['resposta'];abstention=is_explicit_refusal(answer)
 # Mantém a recusa explícita do LLM; falha de validação não é decisão de abstenção do modelo.
 keep_refusal=draft['response_origin']=='regra_de_periodo' or (draft['response_origin']=='llm' and abstention)
 scores=[];added=[]
 if keep_refusal:
  ids=[];text=answer;origin=draft['response_origin'];sources=[]
  if draft['response_origin']=='llm' and 'montante' in norm(question):sources=[doc['doc_id']]
 else:
  # Rascunho como expansão da consulta; pergunta tem peso maior. Sem valores do gabarito.
  expansion=answer[:600] if draft['response_origin']=='llm' else ''
  query=(question+' ')*3+expansion
  keys=list(paragraphs);texts=[paragraphs[k] for k in keys]
  vectors=TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),strip_accents='unicode',sublinear_tf=True).fit_transform(texts+[query])
  similarities=(vectors[:-1]@vectors[-1].T).toarray().ravel()
  ranked=sorted(range(len(keys)),key=lambda i:(-float(similarities[i]),i))
  selected=[keys[i] for i in ranked[:2]]
  scores=[{'paragraph_id':keys[i],'score':float(similarities[i])} for i in ranked]
  ids,added=complement(question,paragraphs,selected)
  text='\n\n'.join(paragraphs[k] for k in ids);sources=[doc['doc_id']];origin='rascunho_llm_e_extracao_por_codigo'
 return {'question':question,'parsed':{'resposta':text,'fontes':sources},'raw_output':draft['raw_output'],'draft_parsed':draft['parsed'],'draft_response_origin':draft['response_origin'],'draft_context_documents':draft['context_documents'],'attempts':draft['attempts'],'prompt_system':draft['prompt_system'],'prompt_user':draft['prompt_user'],'paragraphs':paragraphs,'selection_original':([x['paragraph_id'] for x in scores[:2]] if scores else []),'selected_paragraphs':ids,'coverage_additions':added,'paragraph_ranking':scores,'context_documents':[doc],'retrieval_rule':rule,'response_origin':origin,'period_guard_reason':draft['period_guard_reason'],'literal_match':all(paragraphs[k] in doc['texto_limpo'] for k in ids),'selection_method':'TF-IDF de caracteres 3 a 5; pergunta triplicada + até 600 caracteres do rascunho válido; top2, lide e cobertura. Não é seleção de parágrafos pelo LLM.'}
def run():
 OUT.mkdir(exist_ok=True,parents=True);drafts=json.loads((R/'rag_v3/geracoes.json').read_text());assert len(drafts)==16
 docs={d['doc_id']:d for d in json.loads((R/'documentos.json').read_text())};rankings=json.loads((R/'rag_v2/rankings_e5.json').read_text());rows=[]
 for draft in drafts:
  inference_draft={k:draft[k] for k in ['parsed','raw_output','response_origin','context_documents','attempts','prompt_system','prompt_user','period_guard_reason']}
  row=finalize(draft['question'],rankings[draft['query_id']],docs,inference_draft)
  for key in ['query_id','cohort','target_doc','answerable','expected_answer','required_facts']:row[key]=draft[key]
  row['condition']='rag_com_verificacao_extrativa';rows.append(row)
 (OUT/'geracoes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 config=json.loads((R/'rag_v3/execucao.json').read_text());config['finalizer']={'executed_utc':datetime.now(timezone.utc).isoformat(),'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'coverage_sha256':hashlib.sha256((ROOT/'src/completar_evidencias_rag.py').read_bytes()).hexdigest(),'new_model_calls':0,'uses_saved_run':'rag_v3','response':'Extração literal por código, com rascunho do Qwen como expansão de consulta. Não é síntese livre nem seleção de parágrafos pelo LLM.','development_note':'Implementado após observar v2, v3 e quatro saídas parciais de v4. Todos os exemplos são de desenvolvimento, sem teste cego. Não recebe rótulos/gabaritos na função finalize.'}
 config['incomplete_experiment']={'folder':'rag_v4','completed_outputs':len(json.loads((R/'rag_v4/geracoes.json').read_text())),'note':'Seleção de IDs pelo modelo não concluída; travou em Q16 nas tentativas MPS e CPU. Não usada como execução final, sem completar registros artificialmente.'}
 (OUT/'execucao.json').write_text(json.dumps(config,ensure_ascii=False,indent=2));print('Finalizador executado:',len(rows),'respostas reais com evidências.')
if __name__=='__main__':run()
