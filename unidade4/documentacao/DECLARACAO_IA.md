# Declaração de uso de inteligência artificial

Equipe: **Marcos Borgert e Vitor Gustavo Hornburg**. Disciplina: PLN, FURB, 2026/2. Registro preparado em 07/12/2026.

## IA auxiliar na elaboração

Foi utilizado **OpenAI Codex**, assistente da família **GPT-6**, nesta sessão. O identificador exato do modelo servido não foi exposto no registro acessível, por isso não é informado um nome de versão específico.

O assistente recuperou o histórico disponível, inspecionou o repositório público e os arquivos locais das unidades anteriores, leu o enunciado encontrado em Downloads, programou e executou os experimentos, elaborou consultas e fontes-alvo após leitura da base, auxiliou a revisão das saídas, redigiu a documentação e construiu o pôster. Também realizou verificações dos arquivos e da página. A redação e a programação tiveram auxílio substancial de IA; não se declara que o trabalho foi produzido sem IA.

As anotações de avaliação e a revisão factual são **assistidas por IA e não receberam validação humana independente nesta sessão**. A equipe deve ler e conferir o material antes da submissão. Não se atribui aos integrantes uma revisão que não foi registrada.

## IA no processamento experimental

| Componente | Fornecedor / mantenedor | Modelo | Acesso e configuração |
|---|---|---|---|
| Embeddings | intfloat / autores do E5 | multilingual-e5-small | Pesos públicos baixados; inferência local, 384 dimensões, pooling médio com máscara, normalização L2, prefixos query/passage conforme model card (no código: `query: ` e `passage: `). |
| Geração | Qwen Team | Qwen2.5-0.5B-Instruct | Pesos públicos; inferência local em float32, PyTorch/MPS, sem ajuste fino ou quantização, `do_sample=False`, até 220 tokens novos, três trechos E5, limite de dois por notícia. |

Não foi usada API comercial de inferência nem chave de API. As notícias não foram enviadas a uma API de geração na execução experimental. O desenvolvimento com Codex incluiu a leitura de trechos e resultados no contexto desta conversa.

Na execução inicial, as revisões dos modelos, versões, parâmetros, hashes e datas estão em `../resultados/execucao.json`. Os prompts completos de cada geração e todas as saídas brutas estão em `../resultados/geracoes.json`.

Não foram inventados resultados. Saídas incorretas, incompletas, recusas e falhas de formato foram preservadas e analisadas. As métricas de recuperação são calculadas por código a partir dos rankings; a avaliação factual das respostas contém critérios e justificativas explícitos, sem alegar julgamento humano.

## Prompts

O pedido efetivo do usuário e a instrução usada pelo Qwen constam em `PROMPTS.md`. Não foi criada uma lista fictícia de conversas ou de prompts atribuídos à equipe. Não há transcrição exaustiva das instruções internas de desenvolvimento; os principais usos estão descritos acima.

## Uso adicional na revisão do RAG
Codex auxiliou a criação das oito perguntas complementares, congeladas antes da inferência, os novos prompts, código de seleção, regras de cobertura, análise e revisão assistida. As perguntas foram vistas durante os ajustes, sem teste cego ou validação humana independente. Os critérios da avaliação não foram enviados à inferência.

Qwen2.5-1.5B-Instruct, revisão `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`, rodou localmente, sem API paga ou quantização. A v2 testou modelo/contexto; a v3 acrescentou formato restrito e verificações; a v4 selecionou IDs de parágrafos. A resposta final usa o rascunho v3 para expandir a busca de parágrafos por código, é extraída da notícia e complementada pelo lide e regras explícitas sobre aspectos da pergunta. A v4 concluiu só quatro seleções de IDs e foi interrompida em Q16; não foi usada como execução final. Duas recusas temporais são determinadas por código. Não se atribui ao LLM o texto montado pelas regras nem se afirma que a síntese livre foi resolvida.

Os registros brutos não foram corrigidos. O novo notebook analisa saídas de inferências executadas em scripts, sem apresentá-las como geração dentro das células. A revisão final obteve 6/6 completas originais, 6/6 complementares e 4/4 recusas corretas, neste conjunto de desenvolvimento. Nenhum resultado foi validado por pessoa independente nesta sessão.

## Publicação
Após autorização do usuário, Codex integrou os arquivos da Unidade 4 ao GitHub, ativou GitHub Pages e conferiu 11 recursos públicos sem login, comparando seus hashes aos arquivos locais. Também preparou o texto de envio com base no aviso do fórum fornecido pelo usuário. Nenhuma postagem foi enviada ao AVA.
