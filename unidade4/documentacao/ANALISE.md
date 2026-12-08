# Avaliação: respostas às seis questões do enunciado

## 1. Em que medida os objetivos foram alcançados?
Reutilizamos 316 notícias, comparamos TF-IDF, E5 e RRF e executamos RAG local. A primeira versão teve 0/6 respostas completas. A revisão extrativa alcançou 6/6 nas mesmas perguntas e 6/6 nas complementares. O pôster foi publicado no GitHub Pages e o código foi integrado ao mesmo repositório; o acesso público foi conferido. O estado é registrado em `../resultados/publicacao.json`.

## 2. Quais técnicas foram mais adequadas?
E5 obteve Hit@1 de 94,4%, Hit@5 de 100% e MRR@5 de 0,972 nas 18 consultas. TF-IDF ficou em 66,7%, 88,9% e 0,778; RRF em 88,9%, 100% e 0,931. E5 foi melhor neste recorte, sem demonstrar superioridade geral. A resposta extrativa foi mais fiel aos fatos pedidos do que a síntese livre nesta avaliação.

## 3. As técnicas avançadas e LLMs trouxeram melhorias ou novas possibilidades?
A busca semântica encontrou notícias com paráfrases. O modelo maior sozinho não eliminou omissões ou invenções. O fluxo final combina rascunho Qwen, busca de parágrafos por código, lide, complementação de aspectos por regras e citação literal; obteve 6/6 completas nas perguntas originais. Não atribuímos a melhora exclusivamente ao modelo. A nova saída é extrativa, não uma síntese livre melhorada. Foram 4/4 recusas corretas, duas determinadas por regra temporal.

## 4. Quais são as principais limitações?
Perguntas escritas e avaliadas com IA, vistas no desenvolvimento, sem teste cego ou anotador humano independente. Só 12 perguntas respondíveis e quatro controles na revisão. Não há julgamento exaustivo dos 316 documentos; não usamos Precision@K ou Recall@K como métricas completas. Citação literal reduz a possibilidade de reescrever fatos, mas pode selecionar contexto inadequado, omitir partes ou produzir respostas longas. Não verifica a verdade da notícia fora da base. Mudanças conjuntas e dispositivos diferentes impedem inferir um ganho causal de cada componente ou comparar latência.

## 5. Como a qualidade foi verificada?
Mantivemos CSV, consultas, saídas e notebook originais, conferidos por hash. Recomputamos métricas de busca no experimento inicial. A nova avaliação confere todos os fatos pedidos, fonte, literalidade, moeda, direção e período com revisão assistida por IA. Preservamos prompts, seleções brutas, tentativas intermediárias, regras adicionadas e recusas temporais. 94 verificações finais passaram, incluindo regressões de datas e citações; elas não substituem revisão humana. O novo notebook executa análise e auditoria dos resultados reais produzidos por scripts.

## 6. Quais aprimoramentos podem ser feitos?
Avaliar perguntas novas em um conjunto separado, com revisão pela equipe e julgamento de múltiplas fontes relevantes. Reduzir a extensão das respostas sem perder os fatos, testar outras notícias e regras temporais e avaliar a segurança em casos adversariais. A síntese livre ainda precisa de avaliação própria. Conferir o acesso público antes de enviar o link no fórum do AVA.

As métricas das unidades anteriores tratavam de agrupamento/classificação e outros protocolos; não são diretamente comparáveis. Os tempos registrados não constituem benchmark entre métodos. Detalhes, comandos e todos os resultados: `RAG_MELHORADO.md`.


Teste adicional: retirar o texto do rascunho da consulta de parágrafos manteve 6/6 completas originais e 6/6 complementares. As mesmas decisões de recusa do modelo e da regra temporal foram mantidas, portanto não é um teste sem LLM. Neste recorte, não há evidência de que expandir a busca com o rascunho melhore a completude. A melhora observada deve ser atribuída ao fluxo extrativo combinado, sem alegar que aumentar o gerador resolveu a tarefa. Saídas em `resultados/rag_final/ablacao_expansao.json`; reprodução: `python unidade4/src/ablar_extracao.py`.
