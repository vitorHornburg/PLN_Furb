# Quadro de tecnologias: Unidade 4

| Tecnologia ou abordagem | Utilizada? | Aplicação ou justificativa |
|---|---|---|
| LLMs e modelos de linguagem | Sim | Qwen 0,5B na primeira versão e Qwen 1,5B na revisão, locais e sem ajuste fino; rascunho seguido de extração por código na saída final. E5 como encoder de recuperação. |
| Prompt engineering e saídas estruturadas | Sim | Instrução para usar somente trechos, citar IDs e abster-se; JSON com `resposta` e `fontes`. Parsing após retirar cercas; falhas de formato e conteúdo preservadas. A revisão usa LM Format Enforcer 0.11.3 e JSON Schema no rascunho com IDs limitados às notícias fornecidas. Foram executadas condições de prompt/contexto, sem atribuição causal isolada. |
| RAG e recuperação de informações | Sim | Indexação em trechos, TF-IDF e embeddings comparados, contexto top 3 E5 inicialmente; notícia completa e seleção de parágrafos na revisão, com lide e cobertura por regras. RRF avaliado como terceira recuperação. |
| Agentes e integração com ferramentas | Não no pipeline | A execução segue um fluxo fixo. Não há planejamento dinâmico nem chamadas de ferramentas pelo Qwen. O uso de Codex para elaborar o trabalho é declarado à parte. |
| Modelos locais ou quantizados | Sim, locais; não quantizados | E5 e Qwen 0,5B em float32. Qwen 1,5B em float16/MPS na execução completa. A tentativa adicional de seleção em MPS e CPU foi interrompida e não entrou no resultado final. Sem chave ou API de inferência. |
| Processamento multimodal (texto, imagem, áudio) | Não | O problema usa notícias textuais. Miniatura e gráficos apresentam resultados; não são entradas de um modelo multimodal. |
| Outras técnicas avançadas de PLN | Sim | Recuperação semântica multilíngue e fusão RRF com constante 60. |

## Ferramentas

Python, NumPy, pandas, scikit-learn, PyTorch e Transformers para o experimento; Jupyter/nbclient para o notebook; Matplotlib para gráficos; HTML/CSS/JavaScript sem framework para o pôster. GitHub Pages hospeda o pôster publicado; o registro de acesso público está em `../resultados/publicacao.json`. As versões efetivamente usadas estão em `../resultados/execucao.json`.

Configurações e estágios: `../resultados/rag_final/execucao.json` e `RAG_MELHORADO.md`.
