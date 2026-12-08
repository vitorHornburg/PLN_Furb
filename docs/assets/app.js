'use strict';
const D = window.PLN_RESULTS;
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const pct = n => (n*100).toLocaleString('pt-BR',{maximumFractionDigits:1})+'%';
const dec = n => n.toLocaleString('pt-BR',{minimumFractionDigits:3,maximumFractionDigits:3});
const methods = ['TF-IDF','E5','RRF'];
if (D) {
  $('#removed-promos').textContent=D.audit.removed_promotional_paragraphs;
  function renderMetrics() {
    const type=$('#tipo').value;
    const data=type==='todas'?D.metrics:D.byType.filter(r=>r.type===type);
    $('#bars').innerHTML=methods.map(m=>{
      const row=data.find(r=>r.method===m);
      return `<div class="bar-item" data-method="${m}"><span>${m}</span><div class="bar-track"><div class="bar-fill" style="width:${row['hit@5']*100}%"></div></div><strong>${pct(row['hit@5'])}</strong></div>`;
    }).join('');
    $('#metrics-body').innerHTML=methods.map(m=>{
      const row=data.find(r=>r.method===m);
      return `<tr${m==='E5'?' class="highlight-row"':''}><th scope="row">${m}</th><td class="numeric">${pct(row['hit@1'])}</td><td class="numeric">${pct(row['hit@3'])}</td><td class="numeric">${pct(row['hit@5'])}</td><td class="numeric">${dec(row['mrr@5'])}</td></tr>`;
    }).join('');
    $('#retrieval-summary').textContent=type==='todas'?'18 consultas · 9 pares · 316 notícias · 1.718 trechos':`9 consultas ${type==='lexical'?'lexicais':'com paráfrase'} · mesmas nove fontes-alvo`;
  }
  renderMetrics();$('#tipo').addEventListener('change',renderMetrics);
  const tf=D.metrics.find(x=>x.method==='TF-IDF'),e5=D.metrics.find(x=>x.method==='E5');
  $('#finding').innerHTML=`O E5 encontrou a notícia esperada entre as cinco primeiras nas 18 perguntas. O TF-IDF encontrou em 16. A diferença apareceu nas perguntas com paráfrase: foram 9 acertos para E5 e 7 para TF-IDF. O RRF também acertou as 18 no top 5, mas teve MRR@5 menor que o E5. Esses valores se referem apenas ao conjunto testado.`;
  $('#queries-body').innerHTML=D.queries.filter(q=>q.target_doc).map(q=>`<tr><td>${esc(q.question)}<span class="query-type">${q.id} · ${q.type==='lexical'?'lexical':'paráfrase'} · fonte-alvo ${q.target_doc}</span></td>${methods.map(m=>{
    const r=D.perQuery.find(r=>r.query_id===q.id&&r.method===m);return `<td class="numeric">${r.rank<=5?r.rank:'Fora'}</td>`;
  }).join('')}</tr>`).join('');
  const I=D.ragImproved, S=I.summary;
  $('#rag-score').innerHTML=`<div class="table-scroll"><table><thead><tr><th>Teste</th><th>Primeira versão</th><th>Versão revista</th></tr></thead><tbody><tr><th>Respostas completas nas 6 perguntas originais</th><td>0 / 6</td><td>${S.original_complete} / 6</td></tr><tr><th>Recusas corretas nos 2 controles originais</th><td>2 / 2</td><td>${S.original_controls_correct} / 2</td></tr><tr><th>6 perguntas complementares</th><td>Não testadas</td><td>${S.additional_complete} completas / 6</td></tr><tr><th>2 controles complementares</th><td>Não testados</td><td>${S.additional_controls_correct} recusas corretas / 2</td></tr></tbody></table></div><p>A resposta revista reúne <strong>parágrafos literais da notícia</strong>. O Qwen de 1,5 bilhão de parâmetros produz um rascunho; o código busca parágrafos usando a pergunta e esse rascunho, inclui o primeiro parágrafo e procura aspectos ausentes, como data-base e tipos de débito. Duas recusas por período futuro vêm de uma regra de datas, separada do modelo.</p><p>As mesmas perguntas foram usadas para desenvolver os ajustes. As seis complementares foram congeladas antes dos novos testes, mas também foram vistas durante o desenvolvimento. A revisão foi assistida por IA, sem validação humana independente.</p><img src="assets/graficos/rag_completude.png" alt="Comparação de respostas completas: primeira versão e versão revista, nas seis perguntas originais" style="display:block;width:100%;max-width:680px;height:auto;margin:1.2rem auto">`;
  const examples=I.rows;
  const originLabels={rascunho_llm_e_extracao_por_codigo:'Rascunho do modelo e extração dos trechos por código',llm:'Abstenção do modelo',regra_de_periodo:'Recusa pela data pedida'};
  const verdictLabels={completa_extrativa:'resposta completa com trechos da fonte',abstencao_correta:'sem resposta na base'};
  $('#example').innerHTML=examples.map(g=>`<option value="${g.query_id}">${g.query_id} · ${esc(g.question)}</option>`).join('');
  function renderExample() {
    const g=examples.find(x=>x.query_id===$('#example').value);
    const before=D.generations.find(x=>x.query_id===g.query_id&&x.mode==='RAG_E5');
    const doc=g.context_documents[0];
    $('#rag-example').innerHTML=`<h4>${esc(g.question)}</h4><div class="answer-columns"><div class="answer-block"><small>PRIMEIRA VERSÃO DO RAG</small><pre>${esc(before?before.raw_output:'Pergunta complementar, sem execução na primeira versão.')}</pre></div><div class="answer-block"><small>VERSÃO REVISTA · RESPOSTA EXTRATIVA</small><pre>${esc(g.parsed.resposta)}</pre><p>Fonte: ${esc(g.parsed.fontes.join(', ')||'sem resposta na base')}</p></div></div><div class="review"><strong>Revisão: ${esc(verdictLabels[g.review.verdict]||g.review.verdict.replaceAll('_',' '))}.</strong> ${esc(g.review.note)}<p><strong>Referência para avaliação:</strong> ${esc(g.expected_answer)}</p><p><strong>Origem:</strong> ${esc(originLabels[g.response_origin]||g.response_origin.replaceAll('_',' '))}</p></div><details class="evidence-source"><summary>Fonte e seleção dos parágrafos</summary><a href="${esc(doc.url)}" target="_blank" rel="noopener">${esc(doc.titulo)}</a><p>Publicação: ${esc(doc.data_publicacao)} · ${esc(doc.doc_id)} · ${esc(g.retrieval_rule)}</p><pre>${esc(JSON.stringify({rascunho_bruto_do_modelo:g.raw_output,trechos_da_busca_por_codigo:g.selection_original,trechos_finais:g.selected_paragraphs,complementos_por_regra:g.coverage_additions,recusa_por_periodo:g.period_guard_reason},null,2))}</pre></details>`;
  }
  renderExample();$('#example').addEventListener('change',renderExample);
  $('#discussion-text').innerHTML=`<p>O E5 teve o melhor resultado de busca neste conjunto: Hit@1 de 94,4%, contra 66,7% do TF-IDF. As métricas de recuperação não mudaram nesta revisão.</p><p>A primeira versão não respondeu completamente a nenhuma das seis perguntas. Testamos um modelo maior, contexto ampliado e JSON restrito. Esses ajustes ainda produziram omissões, períodos trocados e informações inventadas. As tentativas estão preservadas nos arquivos.</p><p>Na versão final, trocamos a resposta livre por extração de parágrafos, usando a pergunta e o rascunho do modelo na busca. Mantivemos o primeiro parágrafo da notícia e acrescentamos regras para procurar aspectos da pergunta que ficaram ausentes. Foram ${S.original_complete} respostas completas nas seis perguntas originais e ${S.additional_complete} nas seis complementares. O texto citado permanece igual ao da base, mas pode ser mais longo do que o necessário.</p><p>Um teste sem usar o rascunho na busca dos parágrafos também cobriu 6/6 perguntas originais e 6/6 complementares, mantendo as mesmas decisões de recusa. Não observamos ganho de completude por essa expansão. O resultado combina seleção, regras e mudança de formato. Não permite atribuir a melhora a um único componente nem afirmar que a geração livre foi resolvida. O conjunto é pequeno e foi usado no desenvolvimento; precisamos de perguntas novas e revisão humana.</p><p>Reutilizamos o CSV da Unidade 3. As tarefas e métricas de busca desta etapa diferem das de agrupamento e classificação anteriores.</p>`;
  $('#conclusion-text').textContent=`A revisão passou de zero para ${S.original_complete} respostas completas nas seis perguntas originais. Para isso, o sistema passou a apresentar evidências literais, com busca de parágrafos por código e complementação por regras. A recuperação E5 manteve seus resultados. A avaliação ainda precisa ser ampliada e revisada pela equipe.`;
}
