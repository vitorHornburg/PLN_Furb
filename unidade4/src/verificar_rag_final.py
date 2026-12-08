"""Regressões: datas, citações, rastreabilidade, cobertura e preservação do baseline."""
from pathlib import Path
import json,hashlib
from datetime import date
from experimento_rag_v3 import period_guard
from experimento_rag_v4 import choose_doc
from completar_evidencias_rag import complement
from finalizar_rag_extrativo import is_explicit_refusal,finalize
ROOT=Path(__file__).resolve().parents[1]
def load(p):return json.loads((ROOT/p).read_text())
def run():
 checks=[]
 def ok(test,label):assert test,label;checks.append(label)
 for p,h in load('resultados/rag_v2/baseline_sha256.json').items():ok(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==h,'Baseline intacto: '+p)
 drafts={x['query_id']:x for x in load('resultados/rag_v3/geracoes.json')};rows=load('resultados/rag_final/geracoes.json');ok(len(rows)==16,'16 respostas salvas, sem duplicação');ok(len({r['query_id'] for r in rows})==16,'IDs únicos')
 for row in rows:
  ok(row['literal_match'],'Trechos literais: '+row['query_id'])
  if row['selected_paragraphs']:
   ok(row['parsed']['resposta']=='\n\n'.join(row['paragraphs'][i] for i in row['selected_paragraphs']),'Sem reescrita dos valores: '+row['query_id'])
   ok(row['parsed']['fontes']==[row['context_documents'][0]['doc_id']],'Citação válida: '+row['query_id'])
  ok(row['raw_output']==drafts[row['query_id']]['raw_output'],'Rascunho bruto preservado: '+row['query_id'])
  ok(row['attempts']==drafts[row['query_id']]['attempts'],'Tentativas preservadas: '+row['query_id'])
 cutoff=date(2026,10,19)
 ok(bool(period_guard('Qual foi o lucro no segundo trimestre de 2027?',cutoff)),'Recusa de resultado futuro')
 ok(bool(period_guard('Qual foi o fechamento em 7 de dezembro de 2026?',cutoff)),'Recusa de fechamento futuro')
 ok(period_guard('Qual a previsão de lucro para o segundo trimestre de 2027?',cutoff) is None,'Previsão não é confundida com resultado realizado')
 ok(period_guard('Quando será o pagamento em 23 de outubro de 2026?',cutoff) is None,'Pagamento anunciado não é recusado por ser futuro')
 ok(period_guard('Qual foi o lucro no primeiro trimestre de 2026?',cutoff) is None,'Período histórico permitido')
 # Casos sintéticos independentes dos valores do conjunto: sem gabarito na inferência.
 ids,added=complement('Qual a quantia e a data-base?',{'P01':'Será pago R$ 4,20.','P02':'A data-base é 2 de maio de 2025.'},['P01'])
 ok(ids==['P01','P02'] and bool(added),'Complementa data-base omitida sem conhecer o valor')
 ids,_=complement('Qual a data-base?',{'P01':'A data-base é 2 de maio de 2025.'},[]);ok(not ids,'Regras de cobertura não forçam resposta após abstenção')
 docs={'A':{'doc_id':'A','data_publicacao':'2025-01-01'},'B':{'doc_id':'B','data_publicacao':'2025-02-03'}};rank=[{'doc_id':'A'},{'doc_id':'B'}]
 ok(choose_doc('Na notícia de 3 de fevereiro de 2025, qual foi o valor?',rank,docs)[0]['doc_id']=='B','Data de publicação explícita desambigua top5')
 ok(choose_doc('Qual o valor com pagamento em 3 de fevereiro de 2025?',rank,docs)[0]['doc_id']=='A','Pagamento não é tratado como publicação')
 ok(is_explicit_refusal('Não há informações sobre esse montante.'),'Abstenção explícita reconhecida')
 ok(not is_explicit_refusal('O valor é R$ 4,20. Não há informações sobre outras taxas.'),'Resposta factual com ressalva não vira abstenção')
 rejected=False
 try:finalize('Pergunta',[],{}, {'expected_answer':'não pode entrar'})
 except AssertionError:rejected=True
 ok(rejected,'Finalizador rejeita rótulos de avaliação na entrada')
 report={'passed':len(checks),'failed':0,'checks':checks,'note':'Testa integridade e regressões; não substitui avaliação humana de respostas ou generalização.'}
 (ROOT/'resultados/rag_final/verificacao.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(len(checks),'verificações aprovadas');return report
if __name__=='__main__':run()
