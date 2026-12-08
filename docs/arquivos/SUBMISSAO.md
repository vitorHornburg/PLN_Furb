# Campos para submissão: Mostra Virtual de PLN

**Título:** Busca de notícias financeiras com TF-IDF, embeddings e RAG

**Equipe:** Marcos Borgert e Vitor Gustavo Hornburg

**Modalidade:** A: Pôster digital

**Resumo:** Comparamos busca lexical, semântica e RAG sobre 316 notícias financeiras do Status Invest, reutilizadas das unidades anteriores. TF-IDF, E5 e RRF foram avaliados em 18 consultas sobre nove notícias. E5 encontrou a fonte-alvo no top 5 nas 18 consultas; TF-IDF, em 16. O RRF também alcançou 18, mas teve MRR@5 menor que E5. O RAG inicial com Qwen 0,5B não respondeu completamente às seis perguntas respondíveis. Após testar contexto ampliado e um modelo maior, adotamos rascunhos com Qwen 1,5B e JSON restrito, seguidos de extração de parágrafos por código, lide e complementação por regras. A resposta final preserva os trechos literais. Nessa revisão, foram 6/6 respostas completas nas perguntas originais, 6/6 nas complementares e 4/4 recusas corretas nos controles, duas por regra temporal. O resultado é exploratório, com perguntas vistas no desenvolvimento e revisão assistida por IA, sem validação humana independente. A extração melhora a cobertura neste recorte, mas pode produzir respostas longas e não demonstra que a síntese livre foi resolvida.

**Palavras-chave:** Processamento de Linguagem Natural; Recuperação de informações; RAG

**Repositório:** https://github.com/vitorHornburg/PLN_Furb/

**Link público do pôster:** https://vitorhornburg.github.io/PLN_Furb/ (publicado e acesso sem login conferido).

**Miniatura:** `../../docs/assets/miniatura.png` (PNG). A imagem é uma captura real do pôster preparado nesta entrega.

**Precisa de chave API?** Não. O pôster é estático e apresenta resultados salvos. Os experimentos usaram modelos públicos executados localmente; para reproduzi-los, é necessário baixar os pesos e instalar as bibliotecas.

**Uso de IA:** OpenAI Codex auxiliou elaboração, código, perguntas e revisão. E5 e Qwen foram usados localmente no experimento. Declaração completa em `DECLARACAO_IA.md`.

**Pendências antes do envio:** publicar a postagem no fórum do AVA com a miniatura anexada; revisão final pela equipe.

**Canal de entrega:** [ENVIO DO TRABALHO FINAL, fórum do AVA](https://ava.furb.br/mod/forum/view.php?id=61548).

**Prazo informado pelo professor:** 07/12.

A postagem deve conter link do pôster, título, nomes completos, resumo breve, até três palavras-chave e miniatura anexada. O item de fornecedor/chave API se aplica à modalidade B; este trabalho é modalidade A. O texto do aviso foi fornecido pelo usuário nesta conversa.

**Texto curto pronto para copiar:** `POSTAGEM_FORUM.txt`.
