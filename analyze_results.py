"""Extract reproducible query-level evidence for the project report."""

import argparse
from collections import defaultdict
import csv
import json
from pathlib import Path
from statistics import mean

from nfcorpus import load_queries, read_jsonl
from preprocessing import TextPreprocessor


LEXICAL_NOTES = {
"PLAIN-1473": "O termo técnico kohlrabi aparece no título de MED-4455, primeiro no BM25. O Top-5 semântico contém hibisco, algas e chlorellosis, todos com grau zero. A correspondência literal preserva a entidade da consulta curta neste caso.",
"PLAIN-2081": "MED-4303 contém shelf-life no título e é o primeiro relevante do BM25. Os documentos semânticos devem ser interpretados pela evidência da tabela, que distingue conservação de alimentos de outros sentidos de life. A diferença de NDCG não prova qual componente interno do bi-encoder causou o erro.",
"PLAIN-1288": "O Top-5 semântico traz quatro títulos sobre grapefruit e um sobre grape juice. Os quatro primeiros têm grau zero. O BM25 recupera estudos de uvas, passas e frutas com graus positivos. A proximidade entre grapes e grapefruit produz uma confusão temática observável no ranking.",
"PLAIN-3026": "MED-4470, sobre vitaminas C e E e formação de compostos N-nitroso, é relevante de grau 2. A busca semântica o coloca no Top-10, enquanto o lexical não recupera relevantes no Top-10. É um caso de variação de vocabulário entre o título popular da pergunta e a descrição científica do mecanismo.",
"PLAIN-1537": "O primeiro resultado lexical é MED-4880, com grau zero, apesar da expressão low-carb em seu resumo. O primeiro semântico, MED-4515, tem grau positivo e trata da dieta Eco-Atkins em pessoas. O contraste mostra que coincidência de termos não assegura alinhamento com os julgamentos.",
"PLAIN-2470": "O lexical mistura leite e outros temas, como MED-4839 sobre uma espinha de peixe no pescoço. O semântico prioriza trabalhos sobre leite e fraturas. A ligação entre bones e fracture representa variação de vocabulário observável nos textos, compatível com a vantagem semântica.",
}
RERANK_NOTES = {
"PLAIN-1409": "O Top-10 híbrido não contém relevantes. O reranker promove MED-1958 e MED-3590 às primeiras posições. Seus títulos abordam dioxinas e perigos ambientais, aproximando a lista do tema de toxicantes. Essa é uma interpretação dos pares e movimentos, sem acesso ao mecanismo interno do modelo.",
"PLAIN-1320": "MED-2760 e MED-2758 contêm Physicians' Health Study II no título e têm grau positivo. O reranking promove esses resultados e MED-2761. A consulta contém um caractere de substituição na fonte, reproduzido aqui. O modelo preserva resultados ligados ao estudo mesmo com essa representação.",
"PLAIN-1008": "O NDCG@10 permanece zero, mas os documentos mudam. Portanto, estabilidade da métrica não significa estabilidade do ranking. O Top-10 continua sem documentos julgados relevantes.",
"PLAIN-3085": "MED-4570 e MED-4573 ocupam as duas primeiras posições híbridas com grau 2. O reranker promove materiais amplos sobre vitamina D sem grau positivo e rebaixa esses dois documentos. A afinidade temática dos títulos promovidos não coincide com a relevância atribuída nos qrels.",
}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def cell(value):
    return str(value).replace("|", "/").replace("\n", " ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--results", type=Path, default=Path("results/test"))
    args = parser.parse_args()
    output = args.results / "analysis"
    output.mkdir(exist_ok=True)
    queries, _ = load_queries(args.dataset, "test")
    documents = {item["_id"]: item for item in read_jsonl(args.dataset / "corpus.jsonl")}
    metrics = defaultdict(dict)
    for row in read_csv(args.results / "metrics_per_query.csv"):
        metrics[row["model"]][row["query_id"]] = row
    rankings = {}
    for model in ("lexical", "semantic", "hybrid", "reranking"):
        grouped = defaultdict(list)
        for row in read_csv(args.results / f"results_{model}.csv"):
            grouped[row["query_id"]].append(row)
        rankings[model] = grouped

    def ndcg(model, query_id):
        return float(metrics[model][query_id]["NDCG10"])

    differences = {q: ndcg("semantic", q) - ndcg("lexical", q) for q in queries}
    lexical_ids = sorted(queries, key=lambda q: (differences[q], q))[:3]
    semantic_ids = sorted(queries, key=lambda q: (-differences[q], q))[:3]
    changes = {q: ndcg("reranking", q) - ndcg("hybrid", q) for q in queries}
    gains = sorted(queries, key=lambda q: (-changes[q], q))[:2]
    stable = min(queries, key=lambda q: (abs(changes[q]), q))
    loss = min(queries, key=lambda q: (changes[q], q))

    text = ["# Resultados e análises no test", "",
            "Os casos são selecionados automaticamente pelas diferenças de NDCG@10. "
            "As interpretações usam títulos, texto e qrels. Grau zero pode representar "
            "ausência de julgamento ou julgamento zero. Os scores têm escalas próprias de cada método.", "",
            "| Método | P@10 | Recall@10 | MAP@10 | NDCG@10 |",
            "|---|---:|---:|---:|---:|"]
    for model, values in metrics.items():
        averages = [mean(float(row[key]) for row in values.values())
                    for key in ("P10", "R10", "AP10", "NDCG10")]
        text.append("| " + model + " | " + " | ".join(f"{v:.4f}" for v in averages) + " |")

    lexical_evidence = []
    text += ["", "## Lexical e semântico", ""]
    for label, ids in (("Vantagem lexical", lexical_ids), ("Vantagem semântica", semantic_ids)):
        for q in ids:
            text += [f"### {label} em {q}", "", queries[q], "",
                     f"NDCG@10 lexical {ndcg('lexical', q):.4f}, semântico "
                     f"{ndcg('semantic', q):.4f}. Diferença semântico menos lexical {differences[q]:+.4f}.", ""]
            for model in ("lexical", "semantic"):
                text += [f"Top-5 {model}", "", "| Posição | Documento | Grau | Score | Título |",
                         "|---:|---|---:|---:|---|"]
                query_terms = set(TextPreprocessor.tokenize(queries[q]))
                for row in rankings[model][q][:5]:
                    doc = documents[row["doc_id"]]
                    terms = set(TextPreprocessor.tokenize(doc["title"] + " " + doc["text"]))
                    overlaps = sorted(query_terms & terms)
                    lexical_evidence.append(dict(
                        query_id=q, query=queries[q], model=model, **{k:row[k] for k in ("doc_id","rank","score","relevance")},
                        title=doc["title"], query_terms_found=" ".join(overlaps),
                        document_tokens=len(TextPreprocessor.tokenize(doc["title"] + " " + doc["text"])),
                    ))
                    text.append(f"| {row['rank']} | {row['doc_id']} | {row['relevance']} | "
                                f"{float(row['score']):.6f} | {cell(doc['title'])} |")
                text.append("")
            text += [LEXICAL_NOTES.get(q, "Consulte os títulos, graus e termos coincidentes no CSV de evidências."), ""]

    moves = []
    text += ["## Efeito do reranking", ""]
    for label, q in [("Maior ganho", gains[0]), ("Segundo maior ganho", gains[1]),
                     ("Métrica estável", stable), ("Maior perda", loss)]:
        text += [f"### {label} em {q}", "", queries[q], "",
                 f"NDCG@10 híbrido {ndcg('hybrid',q):.4f}, reranking {ndcg('reranking',q):.4f}, "
                 f"diferença {changes[q]:+.4f}.", "",
                 "| Documento | Grau | Antes | Depois | Título |", "|---|---:|---:|---:|---|"]
        before = {r["doc_id"]:r for r in rankings["hybrid"][q]}
        after = {r["doc_id"]:r for r in rankings["reranking"][q]}
        chosen = set(r["doc_id"] for r in rankings["hybrid"][q][:10] + rankings["reranking"][q][:10])
        for doc_id in sorted(chosen, key=lambda d:int(after[d]["rank"])):
            a,b=before[doc_id],after[doc_id]
            moves.append(dict(query_id=q,case=label,doc_id=doc_id,relevance=b["relevance"],
                              rank_before=a["rank"],rank_after=b["rank"],
                              hybrid_score=a["score"],reranking_score=b["score"],title=documents[doc_id]["title"]))
            text.append(f"| {doc_id} | {b['relevance']} | {a['rank']} | {b['rank']} | {cell(documents[doc_id]['title'])} |")
        text += ["", RERANK_NOTES.get(q,"Inspecione os documentos promovidos e rebaixados na tabela."), ""]

    rag = {(r["query_id"],r["condition"]):r for r in read_csv(args.results/"rag_experiment.csv")}
    criteria = ("fidelidade","completude","utilidade","rastreabilidade")
    agreement_path = args.results/"rag_concordancia.csv"
    text += ["## Avaliação do RAG", ""]
    if agreement_path.exists():
        text += ["Dois integrantes avaliaram as 20 respostas de forma independente, embaralhadas e sem "
                 "a condição. As citações de doc_ids em B ainda permitem inferir a condição. "
                 "As divergências foram resolvidas por consenso. A fidelidade de A e B usa os mesmos "
                 "Top-5 como evidência. Rastreabilidade em A é N/A e fica fora da média.", "",
                 "| Critério | n | Concordância exata | Kappa ponderado |", "|---|---:|---:|---:|"]
        text += [f"| {r['criterio']} | {r['n']} | {float(r['concordancia_exata']):.2f} | "
                 f"{float(r['kappa_ponderado']):.2f} |" if r["kappa_ponderado"] else
                 f"| {r['criterio']} | {r['n']} | {float(r['concordancia_exata']):.2f} | N/A |"
                 for r in read_csv(agreement_path)]
        text.append("")
    else:
        text += ["As notas foram propostas com apoio de IA e validadas por um integrante. "
                 "A condição estava visível durante a pré-avaliação. A fidelidade de A e B usa os mesmos "
                 "Top-5 como evidência. Rastreabilidade em A é N/A e fica fora da média.", ""]
    text += ["| Condição | Fidelidade | Completude | Utilidade | Rastreabilidade |",
             "|---|---:|---:|---:|---:|"]
    for condition in "AB":
        averages=[]
        for criterion in criteria:
            scores=[float(r[criterion]) for (q,c),r in rag.items() if c==condition and r[criterion]!="N/A"]
            averages.append(f"{mean(scores):.2f}" if scores else "N/A")
        text.append("| "+condition+" | "+" | ".join(averages)+" |")
    text += ["", "As 20 respostas analisadas usam limite de 1.024 tokens nas duas condições. "
             "Duas respostas de A terminaram pelo limite de geração.", ""]
    rag_metrics = {r["query_id"]:r for r in read_csv(args.results/"rag_retrieval_metrics.csv")}
    cases = [
        ("Melhora", "PLAIN-2430",
         "A resposta A aproxima prevenção de declínio cognitivo de redução de atrofia. B cita MED-994 e MED-980 "
         "e contrapõe MED-986 sobre cognição. A evidência que permite essa distinção chegou ao contexto. "
         "A fidelidade sobe de 1 para 2. A também atingiu o limite de geração, uma limitação adicional."),
        ("Pouca diferença na conclusão", "PLAIN-2450",
         "A e B concluem que a segurança dos orgânicos depende do aspecto considerado: menos resíduos de "
         "pesticidas e menor risco de bactérias resistentes, sem diferença consistente em contaminação "
         "bacteriana. Completude e utilidade permanecem em 2. A diferença está na fidelidade, que sobe de "
         "1 para 2: A acrescenta afirmações sobre normas regulatórias e segurança aguda que os cinco "
         "documentos não sustentam, enquanto B restringe-se a MED-1140, MED-1178 e MED-1179 e explicita a "
         "falta de evidência clínica. MED-1173, relevante com grau 2, chegou ao contexto, mas não foi "
         "citado; MED-1178 é o único relevante usado na resposta."),
        ("RAG não resolve a necessidade", "PLAIN-238",
         "B descreve fontes de exposição, mas não quantifica a carga corporal pedida. MED-4739 é relevante "
         "e chegou à posição 2 após estar na posição 31 do híbrido. MED-2391 mede contaminação em alimentos, "
         "não uma carga corporal populacional. O conjunto Top-5 não fornece uma estimativa global. "
         "A seleção limitada de contexto e a ausência de explicitação dessa lacuna na geração mantêm "
         "utilidade em 1. O ganho em fidelidade não implica resposta completa à necessidade."),
    ]
    stage_rows=[]
    for label,q,note in cases:
        a,b=rag[q,"A"],rag[q,"B"]
        context_ids=json.loads(b["context_doc_ids"])
        text += [f"### {label} em {q}", "", queries[q], "", note, "",
                 f"Contexto enviado: {', '.join(context_ids)}. P@5 {float(rag_metrics[q]['P5']):.2f}, "
                 f"Recall@5 {float(rag_metrics[q]['R5']):.4f}, Hit@5 {rag_metrics[q]['Hit5']}.", "",
                 "| Documento enviado | Lexical | Semântico | Híbrido | Reranking |",
                 "|---|---:|---:|---:|---:|"]
        for doc_id in context_ids:
            positions = {m:next((r["rank"] for r in rankings[m][q] if r["doc_id"]==doc_id),">100")
                         for m in rankings}
            stage_rows.append(dict(query_id=q,doc_id=doc_id,**positions))
            text.append("| "+doc_id+" | "+" | ".join(positions.values())+" |")
        for condition,row in (("A",a),("B",b)):
            text += ["", f"Resposta {condition}", "", row["answer"], ""]
            for criterion in criteria:
                text.append(f"- {criterion} {row[criterion]}. {row[criterion+'_justificativa']}")
        text.append("")

    write_csv(output/"lexical_semantic_top5.csv",lexical_evidence)
    write_csv(output/"reranking_movements.csv",moves)
    write_csv(output/"rag_context_stages.csv",stage_rows)
    (output/"analise_resultados.md").write_text("\n".join(text)+"\n",encoding="utf-8")
    print(f"Generated analyses in {output}")


if __name__ == "__main__":
    main()
