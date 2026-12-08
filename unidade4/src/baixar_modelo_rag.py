"""Baixa a revisão pública usada no RAG extrativo e verifica o peso."""
from pathlib import Path
import argparse,json,hashlib
from huggingface_hub import snapshot_download
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--destino',default='.modelos/qwen15');a=p.parse_args()
info=json.loads((ROOT/'dados/modelo_rag_v2.json').read_text());dest=Path(a.destino)
snapshot_download(repo_id=info['id'],revision=info['revision'],local_dir=dest,allow_patterns=info['files'])
for name,digest in info['weight_sha256'].items():
 h=hashlib.sha256()
 with (dest/name).open('rb') as f:
  while chunk:=f.read(8*1024*1024):h.update(chunk)
 assert h.hexdigest()==digest,name
(dest/'manifest.json').write_text(json.dumps(info,ensure_ascii=False,indent=2))
print('Modelo baixado e peso conferido:',dest)
