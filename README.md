# Busca híbrida e RAG no NFCorpus

Trabalho Prático 2 de SCC0282 Recuperação de Informação (ICMC/USP, 2º semestre de 2026).
O projeto implementa e avalia um pipeline de recuperação no NFCorpus/BEIR: BM25 sobre
índice invertido próprio, correção ortográfica, busca semântica com bi-encoder, fusão
RRF, reranking com cross-encoder e geração aumentada por recuperação (RAG).

## Integrantes

| Nome | Nº USP |
|---|---|
| Henrique Yukio Sekido | 14614564 |
| Didrick Chancel Lignina Ndombi | 14822368 |

## Componentes e modelos

| Etapa | Escolha |
|---|---|
| Pré-processamento | Título + texto, minúsculas, tokens `[a-z]+`, sem remoção de stopwords, sem stemming/lematização (biblioteca padrão) |
| Modelo lexical | BM25 (k1 = 1,2; b = 0,75) sobre índice invertido implementado do zero ([bm25.py](bm25.py)) |
| Correção ortográfica | Bigramas com marcadores de fronteira, filtro de Jaccard (limiar 0,2, escolhido no dev) e distância de Levenshtein ≤ 2 |
| Embeddings | `sentence-transformers/all-MiniLM-L6-v2`, revisão `c9745ed1`, 384 dimensões, normalização L2, cosseno |
| Fusão | Reciprocal Rank Fusion dos Top-100, k = 10 (escolhido no dev entre 10, 60 e 100) |
| Reranking | `cross-encoder/ms-marco-MiniLM-L6-v2`, revisão `233902d2`, Top-50 do híbrido |
| LLM | Gemini 3.5 Flash-Lite (`gemini-3.5-flash-lite`) pela API gratuita, temperatura 0, até 1.024 tokens, respostas em inglês |

## Ambiente utilizado

- **Linguagem:** Python 3.12.10 (o código requer Python 3.10 ou superior).
- **Bibliotecas:** sentence-transformers 5.7.0, transformers 5.23.0, PyTorch 2.15.0 (build CPU)
  e NumPy 2.5.5. O índice invertido, o BM25, a correção ortográfica, o RRF e as métricas usam
  somente a biblioteca padrão.
- **Hardware:** notebook com Windows 11, CPU Intel Core i7-1255U (10 núcleos) e 16 GB de RAM.
  Bi-encoder e cross-encoder rodaram em CPU. A LLM roda nos servidores do Google, que não
  informam o hardware. Não houve custo de API.

## Instalação

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Baixe o [NFCorpus oficial do BEIR](https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/nfcorpus.zip)
e extraia em `data/nfcorpus`. A pasta deve conter `corpus.jsonl`, `queries.jsonl` e
`qrels/` com `dev.tsv` e `test.tsv`.

Arquivos grandes não fazem parte da entrega e são gerados pelos scripts: os embeddings dos
documentos ficam em `data/embeddings` (cache identificado por hash do corpus e da
configuração), e os modelos são baixados do Hugging Face no primeiro uso. O índice
invertido é construído em memória a cada execução (menos de 1 s).

## Ordem de execução

Todos os comandos rodam na raiz do projeto. Os passos 1 a 4 usam o dev para escolher
parâmetros; os passos 5 a 10 produzem a avaliação final no test.

**Ajustes no dev**

1. Rankings lexical e semântico do dev (o primeiro uso gera os embeddings, cerca de 3 min em CPU):

   ```powershell
   python evaluate_lexical.py data/nfcorpus --split dev --semantic --output results/dev
   ```

2. Escolha do k do RRF (grava `results/dev/rrf_config.json`):

   ```powershell
   python evaluate_hybrid.py data/nfcorpus --split dev
   ```

3. Reranking no dev (opcional, só para conferência; cerca de 25 min em CPU):

   ```powershell
   python evaluate_reranking.py data/nfcorpus --split dev
   ```

4. O limiar de Jaccard é escolhido no dev dentro do próprio passo 6.

**Avaliação final no test**

5. Lexical, semântico, híbrido (com o k do dev) e reranking (cerca de 25 min em CPU):

   ```powershell
   python evaluate_lexical.py data/nfcorpus --split test --semantic
   ```

   ```powershell
   python evaluate_hybrid.py data/nfcorpus --split test
   ```

   ```powershell
   python evaluate_reranking.py data/nfcorpus --split test
   ```

6. Experimento de correção ortográfica (escolhe o limiar no dev e avalia 10 consultas do test):

   ```powershell
   python evaluate_typos.py data/nfcorpus
   ```

7. Prompts do RAG e métricas de recuperação (P@5, Recall@5, Hit@5):

   ```powershell
   python rag_experiment.py data/nfcorpus
   ```

8. Geração das respostas. Defina `RAG_API_KEY` no ambiente ou num arquivo `.env` na raiz
   (o `.env` nunca deve ser entregue). Se `results/test/rag_experiment.csv` já existir,
   mova-o antes; use `--resume` para retomar uma execução interrompida.

   ```powershell
   python rag_experiment.py data/nfcorpus --endpoint https://generativelanguage.googleapis.com/v1beta/openai/chat/completions --model gemini-3.5-flash-lite --max-tokens 1024 --delay 5
   ```

9. Avaliação da geração por dois avaliadores independentes, sem identificação da condição.
   As notas vão de 0 a 2 em fidelidade, completude, utilidade e rastreabilidade, cada uma
   com justificativa.

   a. Gere as planilhas. As 20 respostas são embaralhadas (seed 42) e a condição A/B é
      ocultada. `contextos_top5.md` traz os Top-5 de cada consulta, usados para julgar a
      fidelidade das duas condições.

      ```powershell
      python rag_blind_eval.py export data/nfcorpus
      ```

      Saídas em `results/test/avaliacao/`: `avaliador_1.csv`, `avaliador_2.csv`,
      `contextos_top5.md` e `chave_anonimizacao.csv`. A chave só é aberta depois que as duas
      planilhas estiverem completas.

   b. Cada integrante preenche sozinho a sua planilha (separador `;`, abre no Excel). A
      rastreabilidade é avaliada em todas as respostas, para não revelar a condição, e o
      script a registra como N/A na condição A.

   c. Junte as avaliações:

      ```powershell
      python rag_blind_eval.py merge
      ```

      O script grava a concordância por critério em `results/test/rag_concordancia.csv`
      (concordância exata e kappa de Cohen com pesos quadráticos) e as notas de cada
      avaliador em `avaliacao/avaliacoes_individuais.csv`. Se houver divergências, ele as
      lista em `avaliacao/divergencias.csv`. Os dois preenchem juntos `nota_consenso` e
      `justificativa_consenso`, e o `merge` é executado de novo. Então as notas finais são
      gravadas em `results/test/rag_experiment.csv`.

10. Análises por consulta usadas no relatório (casos lexical × semântico, reranking e RAG):

    ```powershell
    python analyze_results.py data/nfcorpus
    ```

Para inspecionar uma consulta isolada no BM25: `python search.py data/nfcorpus --query-id ID`.

## Decisões de implementação

- **Ranking lexical:** a consulta percorre apenas as posting lists dos seus termos. Quando o
  BM25 encontra menos de 100 documentos, o CSV é completado com documentos de score zero em
  ordem de ID, sem usar qrels, para manter 100 linhas por consulta. Esses documentos não
  foram recuperados e por isso **não entram na fusão RRF**.
- **Métricas:** P@10, Recall@10, AP@10 e NDCG@10 por consulta. Relevante = grau > 0; o Recall
  e a AP dividem pelo total de relevantes nos qrels; o NDCG usa ganho linear e ranking ideal
  com todos os julgamentos. A média de AP10 em `metrics_per_query.csv` é o MAP@10 reportado.
- **RRF:** `RRF(d) = Σ 1/(k + rank_s(d))`, com posições a partir de 1; empates no dev
  favorecem o menor k. O tempo médio da fusão fica em `rrf_config.json`.
- **Reranking:** o cross-encoder pontua consulta + título + texto dos 50 primeiros documentos
  híbridos (máximo de 512 tokens, com truncamento registrado). Empates preservam a ordem
  híbrida. Da posição 51 em diante, a ordem e o score RRF são mantidos.
- **Correção ortográfica:** dicionário com os termos da coleção antes de stemming. As 10
  consultas do test são escolhidas por ordem de ID entre as de NDCG@10 original positivo,
  alterando o maior termo elegível. Os tipos de erro alternam entre inserção, remoção,
  substituição e transposição, e cada erro gera um termo fora do dicionário.
- **RAG:** as 10 perguntas são sorteadas com `random.Random(42)` entre as 42 perguntas do
  test e conferidas contra a lista do enunciado. A condição A recebe só a pergunta; a B
  recebe a pergunta e os Top-5 após o reranking, com doc_ids.

## Arquivos de resultados

Os sete arquivos padronizados ficam em `results/test`: `results_lexical.csv`,
`results_semantic.csv`, `results_hybrid.csv`, `results_reranking.csv`,
`metrics_per_query.csv`, `typo_experiment.csv` e `rag_experiment.csv`. Também estão lá os
metadados (`semantic_metadata.json`, `reranking_metadata.json`, `rrf_config.json`,
`rag_generation_metadata.json`), as métricas de recuperação do RAG e, em `analysis/`, as evidências usadas no relatório. Os JSONs de
`results/dev` registram as escolhas feitas no dev.

O relatório está em `output/pdf/relatorio_ri_t2.pdf`. A versão editável é
`output/relatorio_ri_t2.docx`: edite no Word e exporte de novo para PDF no mesmo caminho.
