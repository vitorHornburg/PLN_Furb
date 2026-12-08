# Conferência do enunciado e estado da entrega

O PDF consultado tem quatro páginas, título **Trabalho da Unidade 4: Etapa Final do Projeto / Mostra Virtual de PLN**, FURB, 2026/2. Foi encontrado em Downloads com o nome `PLN_Trabalho_Unidade_4_Mostra_Virtual.pdf`; o arquivo com sufixo `(1)` citado no pedido não estava presente. O conteúdo da cópia encontrada corresponde ao enunciado referido no histórico. Não é possível provar identidade de bytes com uma cópia `(1)` não disponibilizada.

| Requisito | Evidência / estado |
|---|---|
| Continuidade com o projeto anterior | Mesmo CSV bruto do commit `a1ae5cc`, hash registrado, referência aos notebooks e relatório da Unidade 3. |
| Ao menos uma técnica avançada implementada/experimentada | RAG local com Qwen e E5 executado; saídas completas preservadas. Também recuperação semântica e RRF. |
| Quadro das sete abordagens | `TECNOLOGIAS.md` e seção Tecnologias do pôster. |
| Título e autores | Pôster, README e notebook. |
| Introdução e relevância | Seção Contexto e problema. |
| Objetivos | Seção Objetivos. |
| Dados e metodologia | Seção Dados e metodologia; código e auditoria. |
| Resultados e comparações | Tabelas Hit@K/MRR@5, gráfico, consultas e exemplos RAG. |
| Discussão e limitações | Seção Discussão e `ANALISE.md`, incluindo falhas iniciais e limites da revisão. |
| Conclusões e estágio | Conclusão, limitações do RAG e pendência de publicação. |
| Referências e informações técnicas | Pôster, README, manifesto de versões e revisões. |
| Gráficos, tabelas, imagens e processamento | Gráficos derivados, tabelas interativas de resultados salvos, captura/miniatura e exemplo N002. |
| Avaliação crítica das seis questões | `ANALISE.md`; evidências de recuperação e geração. |
| Página web, não somente imagem ou PDF | HTML/CSS/JS completos em `docs/`, sem backend. |
| Código-fonte, resultados e README no mesmo repositório | Código, documentação e resultados integrados ao mesmo repositório. |
| Link público | Publicado e verificado sem login: https://vitorhornburg.github.io/PLN_Furb/. Registro em `../resultados/publicacao.json`. |
| Declaração de IA com fornecedor/modelo/usos ou prompts | `DECLARACAO_IA.md`, `PROMPTS.md`, `geracoes.json`. Modelo exato da sessão Codex não exposto; não inventado. |
| LLM com acesso e configurações | Qwen 0,5B inicial em float32, até 220 tokens; revisão completa com Qwen 1,5B em float16/MPS, até 256 tokens, JSON restrito e duas tentativas. Detalhes em RAG_MELHORADO.md. |
| Acessibilidade e funcionamento | Conferência visual inicial em `resultados/verificacao_site.json`; revisão funcional em `resultados/rag_final/verificacao_site.json` (16 exemplos e 3 filtros, sem repetir navegador). Acesso público ainda não testado. |
| Dados pessoais/chaves | Não foram criadas ou usadas chaves de inferência. O pacote não inclui arquivos de credenciais, ambiente virtual ou pesos. URLs e autores jornalísticos já constam da base pública original. |

Campos adicionais da Mostra, registrados no histórico: título, equipe, resumo, até três palavras-chave, repositório, link público, miniatura e necessidade de API estão em `SUBMISSAO.md`. O aviso de submissão em imagem não estava acessível nesta sessão; esses campos vêm do histórico recuperado, não de uma nova leitura da captura.

## O que não foi executado

Publicação e alteração remota foram autorizadas posteriormente. Ainda não foram realizadas revisão humana independente, aplicação com pergunta livre, inferência em servidor, fine-tuning, quantização, agentes no pipeline, MCP, multimodalidade e teste em produção. Não são exigidos cumulativamente pelo PDF e não são apresentados como realizados.

A tentativa v4 de seleção de parágrafos pelo modelo foi interrompida em Q16 após quatro perguntas concluídas. Não é apresentada como execução completa. O fluxo final reutiliza as 16 respostas da v3 e executa extração por código, com resultados e ablação próprios.

Canal confirmado pelo aviso fornecido pelo usuário: fórum `https://ava.furb.br/mod/forum/view.php?id=61548`, prazo 07/12. A postagem reúne link público, título, membros, resumo, até três palavras-chave e miniatura.
