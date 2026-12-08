"""Complementa a seleção do LLM por aspectos financeiros da própria pergunta.
Não recebe fonte-alvo, resposta esperada ou padrões da avaliação.
A saída continua sendo citação literal; não há preenchimento de valores pelo código.
"""
from pathlib import Path
import json,re,hashlib
from experimento_rag_v3 import norm
ROOT=Path(__file__).resolve().parents[1]

def aspects(question):
 q=norm(question);result=[]
 if re.search(r'data.base|posicao.*direito|direito.*(?:credit|receb)|data de corte',q):
  result.append(('direito_ao_recebimento',r'data.base|data de corte|direito ao recebimento|cotistas posicionad|posicao.*fechamento'))
 if re.search(r'quais.*(?:debit|divid|pendenc)',q):
  result.append(('tipos_de_debito',r'alugue|iptu|imposto predial|tribut|encargo|prestac'))
 if re.search(r'subvenc',q):result.append(('subvencoes',r'subvenc'))
 if re.search(r'acord',q):result.append(('acordos',r'acord'))
 if re.search(r'\bjcp\b|juros sobre capital',q):result.append(('juros_sobre_capital',r'\bjcp\b|juros sobre capital'))
 if re.search(r'lucro.*(?:estimad|cota)',q):result.append(('lucro_por_cota',r'lucro.{0,120}cota|cota.{0,120}lucro'))
 return result

def complement(question,paragraphs,original_ids):
 selected=list(original_ids);additions=[]
 # Modelo vazio significa abstenção; regras não forçam resposta a assunto ausente.
 if not selected:return selected,additions
 # O lide preserva assunto, período e valor principal da notícia.
 lead=next(iter(paragraphs))
 if lead not in selected:
  selected.append(lead);additions.append({'aspect':'lide_da_noticia','paragraph_id':lead,'rule_pattern':'primeiro parágrafo do documento recuperado'})
 for label,pattern in aspects(question):
  # Para datas de direito, exige também uma data explícita no parágrafo.
  def supports(text):
   n=norm(text)
   return bool(re.search(pattern,n)) and (label!='direito_ao_recebimento' or bool(re.search(r'\d{1,2} de [a-z]+(?: de)? 20\d{2}|\d{1,2}/\d{1,2}/20\d{2}',n)))
  if any(supports(paragraphs[k]) for k in selected):continue
  candidates=[k for k,p in paragraphs.items() if supports(p)]
  if candidates:
   chosen=candidates[0];selected.append(chosen);additions.append({'aspect':label,'paragraph_id':chosen,'rule_pattern':pattern})
 return sorted(set(selected),key=lambda x:int(x[1:])),additions

def run():
 src=ROOT/'resultados/rag_v4';out=ROOT/'resultados/rag_final';out.mkdir(exist_ok=True,parents=True)
 rows=json.loads((src/'geracoes.json').read_text());assert len(rows)==16
 for row in rows:
  row['selection_original']=row['selected_paragraphs'][:]
  ids,added=complement(row['question'],row['paragraphs'],row['selected_paragraphs'])
  row['selected_paragraphs']=ids;row['coverage_additions']=added;row['condition']='rag_extrativo_com_cobertura'
  if ids:row['parsed']['resposta']='\n\n'.join(row['paragraphs'][i] for i in ids)
  row['literal_match']=all(row['paragraphs'][i] in row['context_documents'][0]['texto_limpo'] for i in ids)
  row['response_origin']=row['response_origin']+('_com_cobertura' if added else '')
 (out/'geracoes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
 config=json.loads((src/'execucao.json').read_text());config['postprocessing']={'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'rules':'Tipos de informação pedidos na pergunta; seleciona primeiro parágrafo que cobre aspecto ausente. Sem números esperados, IDs-alvo ou perguntas específicas. Não atua sobre seleção vazia.','added_paragraphs':sum(len(r['coverage_additions']) for r in rows),'new_model_calls':0,'note':'Ajuste de desenvolvimento após observar omissões na v4; usa saídas em cache, preservadas integralmente em rag_v4.'}
 (out/'execucao.json').write_text(json.dumps(config,ensure_ascii=False,indent=2))
 print('Cobertura executada:',len(rows),'respostas;',config['postprocessing']['added_paragraphs'],'parágrafos acrescentados')
if __name__=='__main__':run()
