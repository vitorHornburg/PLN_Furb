"""Conferências de integridade das evidências salvas; não avalia verdade financeira."""
from pathlib import Path
import csv,hashlib,json
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
R=ROOT/'resultados'

def read(name):return json.loads((R/name).read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def verify():
    record=read('execucao.json');docs=read('documentos.json');chunks=read('chunks.json')
    queries=json.loads((ROOT/'dados/consultas.json').read_text());rankings=read('rankings.json')
    assert digest(ROOT/'dados/noticias_financeiras_brutas.csv')==record['data_sha256']
    assert digest(ROOT/'dados/consultas.json')==record['queries_sha256']
    assert digest(ROOT/'src/experimento.py')==record['code_sha256']
    assert len(docs)==record['documents']==316
    assert len({d['url'] for d in docs})==316
    lookup={d['doc_id']:d for d in docs};clook={c['chunk_id']:c for c in chunks}
    assert len(clook)==record['chunks']==len(chunks)
    for c in chunks:
        d=lookup[c['doc_id']]
        assert c['text']==d['texto_limpo'][c['start_char']:c['end_char']]
        assert c['url']==d['url'] and 0<c['tokens']<=180
    for q in queries:
        if q['target_doc']:
            for e in q['evidence_substrings']:assert e in lookup[q['target_doc']]['texto_bruto']
    emb=np.load(R/'embeddings.npy');qe=np.load(R/'query_embeddings.npy')
    assert emb.shape==(len(chunks),384) and qe.shape==(len(queries),384)
    assert np.isfinite(emb).all() and np.isfinite(qe).all()
    assert np.allclose(np.linalg.norm(emb,axis=1),1,atol=1e-5)
    assert np.allclose(np.linalg.norm(qe,axis=1),1,atol=1e-5)
    calculated={m:[] for m in ['TF-IDF','E5','RRF']}
    for q in queries:
        for m,ranking in rankings[q['id']].items():
            assert len(ranking)==len(docs) and len({r['doc_id'] for r in ranking})==len(docs)
            assert all(ranking[i]['score']>=ranking[i+1]['score'] for i in range(len(ranking)-1))
            if q['target_doc']:
                pos=next(i for i,r in enumerate(ranking,1) if r['doc_id']==q['target_doc'])
                calculated[m].append([pos<=1,pos<=3,pos<=5,1/pos if pos<=5 else 0])
    for row in read('metricas.json'):
        expected=np.mean(calculated[row['method']],axis=0)
        assert np.allclose(expected,[row[k] for k in ['hit@1','hit@3','hit@5','mrr@5']])
    csv_rows=list(csv.DictReader(open(R/'ranking_top5.csv')))
    assert len(csv_rows)==20*3*5
    for row in csv_rows:
        expected=rankings[row['query_id']][row['method']][int(row['rank'])-1]
        assert row['doc_id']==expected['doc_id']
    gs=read('geracoes.json');assert len(gs)==16
    assert {(g['query_id'],g['mode']) for g in gs}=={(q['id'],m) for q in queries if q['generation'] for m in ['sem_contexto','RAG_E5']}
    for g in gs:
        assert g['raw_output'].strip()
        for c in g['context_chunks']:assert c['text']==clook[c['chunk_id']]['text']
        assert all(c['text'] in g['prompt_user'] for c in g['context_chunks'])
        if g['mode']=='sem_contexto':assert not g['context_chunks']
        if g['valid_json_schema']:
            parsed=json.loads(g['raw_output'].strip().removeprefix('```json').removesuffix('```').strip())
            assert parsed==g['parsed'] and isinstance(parsed['resposta'],str) and all(isinstance(s,str) for s in parsed['fontes'])
    print('Conferido: hashes, 316 notícias, 1.718 trechos/offsets, vetores 384D, 20 consultas, 300 linhas top 5, métricas e 16 saídas brutas.')
    return {'documents':len(docs),'chunks':len(chunks),'queries':len(queries),'generations':len(gs),'checks':'passed'}

if __name__=='__main__':verify()
