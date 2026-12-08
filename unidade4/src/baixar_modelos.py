from pathlib import Path
import argparse,json
from huggingface_hub import snapshot_download

p=argparse.ArgumentParser(description='Baixa modelos públicos nas revisões usadas no experimento.')
p.add_argument('--destino',default='.modelos')
a=p.parse_args()
root=Path(__file__).resolve().parents[1]
manifest=json.loads((root/'dados/modelos.json').read_text())
for key,info in manifest.items():
    snapshot_download(repo_id=info['id'],revision=info['revision'],
                      allow_patterns=info['files'],local_dir=Path(a.destino)/key)
    print('Modelo disponível:',key)
