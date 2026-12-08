# Revisão das respostas com RAG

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


Teste adicional: retirar o texto do rascunho da consulta de parágrafos manteve 6/6 completas originais e 6/6 complementares. As mesmas decisões de recusa do modelo e da regra temporal foram mantidas, portanto não é um teste sem LLM. Neste recorte, não há evidência de que expandir a busca com o rascunho melhore a completude. A melhora observada deve ser atribuída ao fluxo extrativo combinado, sem alegar que aumentar o gerador resolveu a tarefa. Saídas em `resultados/rag_final/ablacao_expansao.json`; reprodução: `python unidade4/src/ablar_extracao.py`.
