"""Ablação leve: remove só a expansão pelo rascunho; conserva decisões de recusa.
Não é comparação sem LLM: abstenções e regra temporal continuam iguais.
"""
from pathlib import Path
import json,re
from finalizar_rag_extrativo import finalize,is_explicit_refusal
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'resultados'
drafts=json.loads((R/'rag_v3/geracoes.json').read_text());docs={x['doc_id']:x for x in json.loads((R/'documentos.json').read_text())};ranking=json.loads((R/'rag_v2/rankings_e5.json').read_text());rows=[]
for d in drafts:
 payload={k:d[k] for k in ['parsed','raw_output','response_origin','context_documents','attempts','prompt_system','prompt_user','period_guard_reason']};payload=json.loads(json.dumps(payload))
 if not is_explicit_refusal(payload['parsed']['resposta']):payload['parsed']['resposta']=''
 response=finalize(d['question'],ranking[d['query_id']],docs,payload)
 matched=bool(response['selected_paragraphs']) and response['context_documents'][0]['doc_id']==d['target_doc'] and all(re.search(f['pattern'],response['parsed']['resposta'],re.I) for f in d['required_facts']) if d['answerable'] else None
 rows.append({'query_id':d['query_id'],'cohort':d['cohort'],'answerable':d['answerable'],'all_facts_matched':matched,'selected_paragraphs':response['selected_paragraphs'],'answer':response['parsed']})
out={'condition':'sem_expansao_pelo_rascunho','note':'Mesmas decisões de abstenção do modelo e regra temporal. Retira somente o texto do rascunho da consulta TF-IDF. Sem novas chamadas de modelo, sem rótulos na função finalize. Triagem assistida, conjunto de desenvolvimento.','original_complete':sum(x['cohort']=='comparacao_original' and x['all_facts_matched'] is True for x in rows),'additional_complete':sum(x['cohort']=='complementar' and x['all_facts_matched'] is True for x in rows),'rows':rows}
(R/'rag_final/ablacao_expansao.json').write_text(json.dumps(out,ensure_ascii=False,indent=2));print(out['original_complete'],out['additional_complete'])
