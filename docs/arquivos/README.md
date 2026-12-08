# Busca de notícias financeiras com TF-IDF, embeddings e RAG

**Marcos Borgert e Vitor Gustavo Hornburg** · FURB · Ciência da Computação · PLN 2026/2

**Unidade 4: Modalidade A: pôster digital** · Execução em 07/12/2026

O projeto compara TF-IDF, embeddings multilíngues E5 e fusão de rankings RRF na busca de notícias financeiras. O RAG inicial usa Qwen2.5-0.5B-Instruct; a revisão usa Qwen2.5-1.5B-Instruct para gerar um rascunho e um finalizador que extrai evidências literais por código, com complementação por regras. O pôster apresenta resultados reais, incluindo falhas do gerador.

## Abrir a entrega

- Pôster: [docs/index.html](docs/index.html). Pode ser aberto diretamente no navegador; os resultados são carregados por um arquivo JavaScript local, sem servidor ou API.
- [Notebook](unidade4/notebooks/PLN_Unidade4_Executado.ipynb), [código](unidade4/src/experimento.py), [resultados](unidade4/resultados/) e [documentação](unidade4/documentacao/).
- [Resumo e campos de submissão](unidade4/documentacao/SUBMISSAO.md).
- [Quadro de tecnologias](unidade4/documentacao/TECNOLOGIAS.md), [declaração de IA](unidade4/documentacao/DECLARACAO_IA.md) e [prompts efetivos](unidade4/documentacao/PROMPTS.md).

**Estado:** pôster publicado e acesso público conferido: [https://vitorhornburg.github.io/PLN_Furb/](https://vitorhornburg.github.io/PLN_Furb/). Código, dados e resultados integrados ao repositório. A postagem no fórum do AVA e a revisão final pela equipe ainda estão pendentes.

## Resultados principais

| Método | Hit@1 | Hit@3 | Hit@5 | MRR@5 |
|---|---:|---:|---:|---:|
| TF-IDF | 66,7% | 88,9% | 88,9% | 0,778 |
| E5 | 94,4% | 100% | 100% | 0,972 |
| RRF | 88,9% | 94,4% | 100% | 0,931 |

São 18 consultas, organizadas em **9 pares lexical/paráfrase**, sobre 316 notícias. Cada consulta tem uma **fonte-alvo conhecida**; as outras notícias não receberam julgamento exaustivo de relevância. Por isso usamos Hit@K e MRR@5, e não apresentamos Precision@K ou Recall@K como se houvesse anotação completa. Os nove pares não são 18 fatos independentes. As perguntas e anotações foram elaboradas pelo assistente de IA após leitura do corpus, sem revisão humana independente; são uma avaliação exploratória de desenvolvimento, não um benchmark externo.

O RAG foi executado em seis perguntas respondíveis e dois controles fora da base, nas condições com e sem contexto, totalizando 16 gerações. Na revisão assistida por IA, as seis respostas RAG tiveram **0 completas, 2 parciais, 3 abstenções indevidas e 1 saída sem resposta factual**. Os dois controles receberam abstenção correta, também observada sem contexto. O gerador sem contexto produziu duas afirmações não fundamentadas. As saídas brutas estão preservadas; não foram corrigidas para a apresentação.

## Revisão do RAG executada em 07/12/2026

A primeira versão continua preservada: **0/6 respostas completas**. A revisão final obteve **6/6 nas mesmas perguntas** e **6/6 nas perguntas complementares**, com **4/4 recusas corretas nos controles**. Essas contagens se referem a respostas **extrativas**, formadas por parágrafos literais. Não são resultados de geração livre nem evidência de generalização.

O E5 recupera a notícia; uma data de publicação explicitamente pedida permite escolher uma notícia dessa data entre o top 5. Qwen2.5-1.5B-Instruct gera um rascunho com JSON restrito. O finalizador usa a pergunta triplicada e até 600 caracteres do rascunho válido como consulta TF-IDF de caracteres (3 a 5), selecionando dois parágrafos. A escolha de parágrafos é feita por código, não pelo LLM. O código mantém o primeiro parágrafo e completa aspectos da pergunta ausentes na seleção: direito ao recebimento/data-base, tipos de débito, subvenções, acordos, JCP e lucro por cota. As regras consultam o texto, sem preencher números ou receber gabarito/ID-alvo. A resposta final concatena os parágrafos da fonte em ordem; não há revisão manual das saídas brutas.

Dois controles de resultado/fechamento posteriores à última publicação são recusados por regra de período, separada do modelo. Essa regra não bloqueia pagamentos anunciados nem previsões. O teste de culinária e o montante não informado na notícia não dependem dessa regra temporal.

Os testes intermediários com contexto ampliado e modelo maior ainda tiveram omissões e afirmações sem suporte, incluindo IFIX de uma data ausente e lucro de 2027 com valor de 2026. JSON restrito também não resolveu, sozinho, a qualidade factual. Todas as tentativas estão preservadas em `resultados/rag_v2/`, `rag_v3/` e `rag_v4/`. A saída final está em `rag_final/`.

São 16 perguntas congeladas antes dos novos testes: 6 originais respondíveis, 6 complementares em outras notícias e 4 controles. Elas foram vistas durante o desenvolvimento; **não há teste cego, conjunto externo nem revisão humana independente**. Os padrões de avaliação servem à triagem; a revisão assistida por Codex confere moeda, direção, período e fonte. A extração pode produzir respostas mais longas e incluir informações adicionais da notícia. Não valida a veracidade editorial fora do corpus.

Modelo novo: `Qwen/Qwen2.5-1.5B-Instruct`, revisão `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`. Peso SHA-256 `dd924a11b4c220f385b51ffa522daea7c9f3d850e31b162bb5661df483c6d3ee`. A execução completa v3 usada no finalizador rodou em MPS/float16. Uma experiência adicional v4 tentou seleção de IDs pelo modelo, mas concluiu somente quatro perguntas: as tentativas seguintes foram interrompidas em Q16, em MPS e CPU. Essa experiência incompleta está preservada e não é usada como resultado final. Não comparamos latências entre condições ou dispositivos. O aumento de modelo e as outras mudanças não são uma ablação causal isolada.

A execução completa v3 teve 19 chamadas de modelo (incluindo repetições) e 2 respostas por regra temporal. O finalizador reutilizou essas saídas, sem novas inferências. A v2 guarda 40 registros, dos quais 8 são baseline reutilizado e 32 são novas inferências; a v3 guarda 16 respostas e 19 chamadas, incluindo repetições. Interrupções anteriores à gravação de uma resposta não são contadas como gerações concluídas.

A verificação final aprovou 94 checagens de integridade e regressão, incluindo citações válidas, texto literal, datas, preservação de oito arquivos originais e regras em casos sintéticos. Isso não substitui validação humana.

### Reproduzir a revisão

```bash
python -m pip install -r unidade4/requirements.txt
python unidade4/src/baixar_modelo_rag.py --destino .modelos/qwen15
python unidade4/src/experimento_rag_v3.py --model-root .modelos/qwen15
python unidade4/src/finalizar_rag_extrativo.py
python unidade4/src/avaliar_rag_final.py
python unidade4/src/verificar_rag_final.py
```

Para repetir tudo do zero, primeiro arquive/mova `unidade4/resultados/rag_v3/` em uma cópia de trabalho. O script retoma IDs já salvos. Os rankings E5 das 16 perguntas estão no pacote em `rag_v2/rankings_e5.json`; o comando v3 os reutiliza. O processo de preparação das oito novas consultas está em `experimento_rag_v2.py --stage prepare` e exige E5 local. Não são necessários pesos para abrir o site ou analisar os resultados. Para inferir, são cerca de 3,1 GB de pesos novos, além de bibliotecas, memória e cache. Não houve API paga ou quantização.

O notebook `PLN_Unidade4_RAG_Melhorado_Executado.ipynb` executa a análise das saídas e as verificações; as inferências desta revisão foram executadas pelos scripts, fora das células. O notebook original permanece intacto.

## Dados e continuidade

Fonte: [PLN_Furb](https://github.com/vitorHornburg/PLN_Furb/), commit `a1ae5cc2dc5a3ffd603338017dbac2ff829d6bf5`.

O CSV bruto original foi copiado sem alteração. SHA-256: `924a8700c75bf5a990304b7a76f529875d175d9c6948e698b4c03812754d40e5`.

- 316 notícias: 116 Negócios, 100 FIIs e 100 Fiagro.
- Publicações de 20/04 a 19/10/2026; coleta anterior em 19/10/2026, com horários UTC em 20/10 no log.
- Amostra de conveniência por listagens editoriais. Sem nova coleta de notícias nesta etapa.
- Nenhum corpo vazio ou URL/corpo exatamente duplicado. A limpeza desta etapa removeu 29 parágrafos que continham `Black Friday` ou `Participe da live gratuita`. A regra e a contagem diferem do tratamento anterior; o bruto permanece intacto.
- 1.718 trechos de até 180 subtokens do tokenizer E5, sobreposição de 40. Título adicionado na indexação e no contexto. Categorias e URLs não são usadas como texto do ranking.

O notebook e o relatório anteriores já incluem BoW, TF-IDF, Word2Vec, BERTimbau, agrupamento, classificação, sentimento e entidades. Inspecionamos esses arquivos e reaproveitamos a base ampliada. As métricas desta entrega foram recalculadas; não são uma comparação direta com silhueta, classificação ou escores das buscas anteriores, que tinham outro protocolo.

## Reproduzir o experimento inicial

Testado com **Python 3.13.14**, PyTorch 2.15.0 e Transformers 4.57.6 em macOS/Apple Silicon, usando MPS, float32, semente 42 e quatro threads CPU. O código aceita CPU. Versões e revisões dos modelos estão em [execucao.json](unidade4/resultados/execucao.json); o ambiente completo está em `unidade4/requirements-lock.txt`.

Na raiz desta entrega:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r unidade4/requirements.txt
python unidade4/src/experimento.py
```

O primeiro uso baixa os dois modelos públicos do Hugging Face nas revisões fixadas. Não é necessária chave de API nem conta para a inferência local. São aproximadamente 1,5 GB de pesos, além das bibliotecas e cache. **Os pesos e o ambiente virtual não fazem parte do pacote.** Há custo de armazenamento, memória e processamento local, mas não foi usada API de inferência paga.

Para baixar antes e executar sem rede:

```bash
python unidade4/src/baixar_modelos.py --destino .modelos
python unidade4/src/experimento.py --model-root .modelos --device cpu
```

O dispositivo automático é MPS quando disponível; caso contrário, CPU. Não há promessa de saídas numericamente idênticas entre versões, processadores e dispositivos. As revisões dos pesos, parâmetros e hashes são registrados.

Para usar o notebook, selecione o kernel do ambiente acima e execute a partir da pasta do notebook. Por padrão ele analisa as evidências salvas. Para repetir a inferência, defina `PLN_RUN_INFERENCE=1`; `PLN_MODEL_ROOT` pode apontar para a pasta local de modelos. O notebook original entregue registra a execução completa da inferência inicial. O notebook novo da revisão analisa as saídas salvas. Ele também gera gráficos e confere métricas e rastreabilidade.

```bash
python unidade4/src/verificar_resultados.py
```

Após uma nova execução, revise novamente `avaliacao_geracao.csv` e as conclusões antes de atualizar a página. Para reconstruir os arquivos de resultados e downloads do pôster, use `python unidade4/src/atualizar_poster.py`. Os textos de análise e contagens explicativas do pôster correspondem a este protocolo e também devem ser revisados se ele mudar.

A verificação de resultados confere hashes, dimensões, normalização dos embeddings, correspondência entre trechos e corpos, rankings, recomputação das métricas, consultas/fontes e preservação das saídas. Não substitui revisão de qualidade por pessoas.

## Pôster e GitHub Pages

O diretório `docs/` contém todo o site estático: HTML, CSS, JavaScript, miniatura e arquivos para download. Não precisa de Python, chave ou modelo no navegador.

Para visualizar por HTTP:

```bash
python3 -m http.server 8000 --directory docs
```

Abra `http://localhost:8000`. Não há consulta livre ou geração ao vivo; o seletor permite inspecionar somente experimentos já executados, como cabe à modalidade A.

Os arquivos `docs/` e `unidade4/` são integrados ao mesmo repositório do semestre. Os notebooks, PDFs e `dados/` anteriores são preservados. Este pacote contém os arquivos da Unidade 4; o repositório mantém também as etapas anteriores.

No GitHub: Settings → Pages → Deploy from a branch → selecionar a branch que recebeu os arquivos e a pasta `/docs` → Save. [Instruções oficiais](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

Pôster publicado: https://vitorhornburg.github.io/PLN_Furb/. O estado da publicação está em `unidade4/resultados/publicacao.json`.

## Limitações e bloqueios

O experimento não testa atualização contínua, qualidade com usuários, desempenho em produção, robustez adversarial nem recomendação de investimento. A primeira versão pequena não respondeu completamente às perguntas desta amostra. A revisão extrativa e seus quatro controles são exploratórios, sem demonstrar segurança geral. O JSON da primeira versão foi solicitado somente por prompt; a revisão usa decodificação restrita para o rascunho e extrai parágrafos por código.

Não foram executados fine-tuning, quantização, agentes no pipeline, MCP ou inferência multimodal. O assistente de elaboração usou ferramentas para desenvolver a entrega; isso é diferente de haver um agente no sistema experimental. Pôster publicado e acesso público conferido. Sem revisão humana da equipe nesta sessão.

## Referências

- FURB. *Trabalho da Unidade 4: Etapa Final do Projeto: Mostra Virtual de PLN*, 2026/2. PDF local consultado: `PLN_Trabalho_Unidade_4_Mostra_Virtual.pdf`, quatro páginas. O arquivo foi encontrado em Downloads; o sufixo `(1)` não estava presente na cópia local.
- [Material da disciplina, aulas 1 a 14](https://mrspiess.cloud/aulas/pln-2026/aula-1). Aulas 10 (LLMs), 12 (RAG), 13 (agentes) e 14 (MCP) consultadas nesta etapa para delimitar o escopo; as unidades anteriores tratam das representações lexicais e embeddings.
- [intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small), revisão `614241f622f53c4eeff9890bdc4f31cfecc418b3`, licença MIT.
- [Qwen/Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct), revisão `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`, licença Apache-2.0.
- [Qwen/Qwen2.5-0.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct), revisão `7ae557604adf67be50417f59c2c2f167def9a775`, licença Apache-2.0.
- Cormack, Clarke e Buettcher. [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114), SIGIR 2009.

As notícias pertencem aos respectivos autores e editores. A base já estava no repositório público da equipe. Atribuição e reutilização acadêmica não equivalem a uma autorização irrestrita de republicação. Esta entrega não adiciona uma licença própria ao conteúdo jornalístico.


Teste adicional: retirar o texto do rascunho da consulta de parágrafos manteve 6/6 completas originais e 6/6 complementares. As mesmas decisões de recusa do modelo e da regra temporal foram mantidas, portanto não é um teste sem LLM. Neste recorte, não há evidência de que expandir a busca com o rascunho melhore a completude. A melhora observada deve ser atribuída ao fluxo extrativo combinado, sem alegar que aumentar o gerador resolveu a tarefa. Saídas em `resultados/rag_final/ablacao_expansao.json`; reprodução: `python unidade4/src/ablar_extracao.py`.
