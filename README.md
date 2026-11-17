# Busca lexical no NFCorpus

Requer Python 3.10 ou superior. O baseline usa somente a biblioteca padrão.

1. Baixe o [NFCorpus oficial do BEIR](https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/nfcorpus.zip).
2. Extraia para `data/nfcorpus`. Esse diretório deve conter `corpus.jsonl`, `queries.jsonl` e `qrels/dev.tsv`.
3. Execute:

```powershell
python search.py data/nfcorpus
python search.py data/nfcorpus --query-id ID_DA_CONSULTA
```

O comando seleciona uma consulta do dev e mostra até dez documentos com correspondência lexical.
A saída inclui o grau de relevância (zero para documentos sem julgamento), as estatísticas
do índice e os tempos de indexação e consulta.

O baseline reaproveita o BM25 do T1 (k1=1.2, b=0.75). Usa título e texto, tokens
alfabéticos em minúsculas, sem remoção de stopwords ou stemming. O ranking percorre
as listas dos termos da consulta e ordena os documentos que receberam score.

## Avaliacao lexical em lote

```powershell
python evaluate_lexical.py data/nfcorpus --output results/dev
```

O comando avalia todas as consultas de `qrels/dev.tsv` e gera
`results_lexical.csv` e `metrics_per_query.csv`. Quando ha menos de 100
candidatos lexicais, completa o ranking com documentos de score zero, em ordem
de ID. O preenchimento nao usa os julgamentos de relevancia e examina no maximo
100 IDs da lista ordenada. As metricas usam exatamente o ranking exportado.

A AP@10 usa como denominador todos os relevantes nos qrels. O NDCG@10 usa
ganho linear e o ranking ideal de todos os julgamentos da consulta. O comando
tambem exibe as medias e os tempos de indexacao e consulta.

## Busca semantica e comparacao no dev

```powershell
python -m pip install -r requirements.txt
python evaluate_lexical.py data/nfcorpus --semantic --output results/dev
```

O comando avalia os dois modelos sobre as mesmas consultas e julgamentos.
Gera os dois rankings Top-100 e um `metrics_per_query.csv` com ambos os modelos.
O bi-encoder inicial e all-MiniLM-L6-v2. A busca usa cosseno por produto
escalar de vetores normalizados em L2. O primeiro uso baixa o modelo e
salva os embeddings em `data/embeddings`; as execucoes seguintes reutilizam
o cache quando o corpus e a configuracao sao os mesmos.
O arquivo `semantic_metadata.json` registra revisao do modelo, versoes,
dimensao, limite de tokens, truncamento e tempos.

## Busca hibrida com RRF

Depois de exportar os rankings lexical e semantico do dev, execute:

```powershell
python evaluate_hybrid.py data/nfcorpus --results results/dev
```

O script funde os Top-100, testa k=10, 60 e 100 pelo NDCG@10 medio do dev
e grava o vencedor em `rrf_config.json`. Empates favorecem o menor k.
A saida inclui `results_hybrid.csv` e atualiza `metrics_per_query.csv`
com lexical, semantico e hibrido.

## Reranking no dev

Com os tres rankings do dev ja gerados, execute:

```powershell
python evaluate_reranking.py data/nfcorpus --limit 1
python evaluate_reranking.py data/nfcorpus --results results/dev
```

O primeiro comando verifica uma consulta sem alterar os CSVs. A execucao
completa usa o cross-encoder MS MARCO MiniLM-L6-v2, treinado para ranking de
texto, e pontua pares de consulta com titulo e texto dos 50 primeiros
documentos hibridos. Empates preservam a ordem hibrida. Da posicao 51 em
diante, o CSV conserva a ordem e o score RRF. Os scores das duas faixas
correspondem a etapas diferentes.

A execucao completa grava `results_reranking.csv`, atualiza
`metrics_per_query.csv` com os quatro metodos e registra revisao, limite de
tokens, pares truncados e tempo medio em `reranking_metadata.json`.
Use `--revision` para fixar a revisao registrada ao reproduzir o experimento.

## Avaliação final no test

Com a configuração de RRF já escolhida no dev, execute na ordem:

```powershell
python evaluate_lexical.py data/nfcorpus --split test --semantic
python evaluate_hybrid.py data/nfcorpus --split test
python evaluate_reranking.py data/nfcorpus --split test
```

Os três comandos gravam em `results/test`. A fusão lê o k fixado em
`results/dev/rrf_config.json` e avalia apenas esse valor. O último comando
grava os quatro métodos no CSV de métricas por consulta. Os embeddings
dos documentos podem ser reutilizados entre os splits.

## Experimento com e sem RAG

```powershell
python rag_experiment.py data/nfcorpus
```

O comando extrai os Top-5 do reranking para as dez perguntas fixas do test,
prepara os 20 prompts em `rag_prompts.csv` e calcula P@5, Recall@5 e Hit@5
em `rag_retrieval_metrics.csv`.

Para gerar as respostas, informe o modelo e o endereco completo de um
endpoint compativel com Chat Completions. Defina `RAG_API_KEY` no ambiente
se o endpoint exigir autenticacao.

```powershell
python rag_experiment.py data/nfcorpus --endpoint URL_DO_ENDPOINT --model ID_DO_MODELO
```

A rodada principal usa temperatura zero e limite de 1.024 tokens nas duas
condicoes. O padrao do script e 1.024 tokens. O endpoint precisa aceitar esses parametros e comportar os cinco
documentos completos mais a resposta. Cada resposta e salva no CSV de
progresso durante a execucao. O arquivo final e `rag_experiment.csv`. As
notas ficam prontas para preenchimento humano. Para fidelidade de A, use
como evidencia os documentos da condicao B da mesma pergunta.

## Correção ortográfica

```powershell
python evaluate_typos.py data/nfcorpus
```

O dicionário usa os tokens da coleção antes de stemming. O corretor gera
candidatos pelo índice de bigramas com marcadores de fronteira, filtra por
Jaccard e escolhe pela distância de Levenshtein, com máximo de duas operações.
Empates usam Jaccard, frequência no corpus e ordem alfabética.

O limiar de Jaccard é escolhido entre 0,2, 0,3 e 0,4 em 30 consultas do dev,
pelo NDCG@10 médio das consultas corrigidas. Empates favorecem o menor limiar.
A seleção das consultas é determinística por ID, exige NDCG@10 original
positivo e altera o maior termo conhecido elegível. Os tipos de erro alternam
entre inserção, remoção, substituição e transposição. Cada alteração deve
produzir uma palavra ausente do dicionário. A escolha não depende da perda
causada pelo erro nem do sucesso da correção no test.

O CSV `results/test/typo_experiment.csv` contém as três consultas,
os NDCG@10 e a fração de perda recuperada por consulta. Quando o erro não
reduz o NDCG@10, a recuperação fica vazia e o status registra esse caso.
O experimento é separado dos demais rankings e usa somente o BM25.

## Rodada principal de RAG e avaliação validada

O modelo escolhido foi Gemini 3.5 Flash-Lite, pela API gratuita, com respostas
em inglês, temperatura zero, limite de 1.024 tokens e intervalo de cinco
segundos entre chamadas. A chave pode ser definida em RAG_API_KEY no ambiente
ou no arquivo .env na raiz do projeto.

```powershell
python rag_experiment.py data/nfcorpus --endpoint https://generativelanguage.googleapis.com/v1beta/openai/chat/completions --model gemini-3.5-flash-lite --max-tokens 1024 --delay 5
```

Para uma execução interrompida, use o mesmo comando com --resume. Para repetir
uma rodada completa, arquive primeiro seus resultados em outro diretório.
Duas respostas sem RAG ainda atingiram o teto de
1.024 tokens. Os metadados registram o motivo de término por resposta.

As notas preliminares por IA foram validadas pelo usuário e incorporadas ao
rag_experiment.csv. A condição era visível na pré-avaliação, sem avaliação
cega ou evidência de dois avaliadores independentes.

## Análises por consulta

```powershell
python analyze_results.py data/nfcorpus
```

O comando seleciona os três maiores ganhos de cada método entre lexical e
semântico e os dois maiores ganhos, um caso de métrica estável e a maior
perda do reranking. Empates seguem a ordem de query_id. As tabelas incluem
scores, graus de relevância, títulos e mudanças de posição. As interpretações
dos casos atuais são acompanhadas das evidências extraídas dos arquivos.

O texto de apoio ao relatório fica em
results/test/analysis/analise_resultados.md. O mesmo diretório contém as
evidências dos Top-5, os movimentos de ranking e as posições dos documentos
de contexto nos quatro métodos para três casos de RAG.

A entrega deve incluir os sete CSVs de results/test com os nomes padronizados.
Os arquivos de histórico documentam rodadas anteriores e podem ser
preservados fora do pacote final. O PDF do relatório, os dados dos autores
e a descrição do hardware ainda precisam ser completados.
