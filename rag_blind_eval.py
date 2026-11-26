"""Blind, independent two-rater evaluation of the RAG answers.

export: shuffles the 20 answers, hides the condition (A/B) and writes one sheet per rater,
        the anonymization key and the Top-5 texts used as evidence for each question.
merge:  checks both sheets, reports agreement per criterion (exact agreement and quadratic
        weighted Cohen's kappa), lists disagreements for consensus and, once every
        disagreement has a consensus score, writes the final scores to rag_experiment.csv.
"""

import argparse
import csv
import json
import random
from pathlib import Path

from nfcorpus import load_document_texts


CRITERIA = ("fidelidade", "completude", "utilidade", "rastreabilidade")
RATERS = ("avaliador_1", "avaliador_2")
SCORES = ("0", "1", "2")
METHOD = ("Dois avaliadores independentes, respostas embaralhadas e sem a condição; "
          "divergências resolvidas por consenso")


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        header = source.readline()
        source.seek(0)
        delimiter = ";" if header.count(";") > header.count(",") else ","
        return list(csv.DictReader(source, delimiter=delimiter))


def write_csv(path, rows, fields=None, delimiter=","):
    # utf-8-sig and ";" keep accents and columns intact when the sheets are opened in Excel (pt-BR).
    with path.open("w", encoding="utf-8-sig", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=fields or list(rows[0]), delimiter=delimiter)
        writer.writeheader()
        writer.writerows(rows)


def export(args):
    folder = args.results / "avaliacao"
    targets = [folder / f"{rater}.csv" for rater in RATERS] + [folder / "chave_anonimizacao.csv"]
    if not args.force and any(path.exists() for path in targets):
        raise ValueError(f"Evaluation files already exist in {folder}. Use --force to overwrite.")
    rows = read_csv(args.results / "rag_experiment.csv")
    if len(rows) != 20 or any(not row["answer"].strip() for row in rows):
        raise ValueError("rag_experiment.csv must contain the 20 generated answers.")

    contexts = {row["query_id"]: json.loads(row["context_doc_ids"])
                for row in rows if row["condition"] == "B"}
    order = list(range(len(rows)))
    random.Random(args.seed).shuffle(order)
    sheet, key = [], []
    for position, index in enumerate(order, 1):
        row, item_id = rows[index], f"R{position:02}"
        key.append(dict(item_id=item_id, query_id=row["query_id"], condition=row["condition"]))
        item = dict(item_id=item_id, query_id=row["query_id"], query=row["query"],
                    evidencia_top5=" ".join(contexts[row["query_id"]]), answer=row["answer"])
        for criterion in CRITERIA:
            item[criterion] = ""
            item[f"{criterion}_justificativa"] = ""
        sheet.append(item)

    folder.mkdir(parents=True, exist_ok=True)
    for rater in RATERS:
        write_csv(folder / f"{rater}.csv", sheet, delimiter=";")
    write_csv(folder / "chave_anonimizacao.csv", key)

    documents = load_document_texts(args.dataset)
    lines = ["# Evidência Top-5 por consulta", "",
             "Mesmos documentos para julgar a fidelidade de todas as respostas da consulta.", ""]
    for query_id, doc_ids in contexts.items():
        query = next(row["query"] for row in rows if row["query_id"] == query_id)
        lines += [f"## {query_id}: {query}", ""]
        for doc_id in doc_ids:
            lines += [f"**[{doc_id}]** {documents[doc_id]}", ""]
    (folder / "contextos_top5.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(sheet)} anonymized answers for {len(RATERS)} raters in {folder}. "
          "Do not open chave_anonimizacao.csv before both sheets are complete.")


def weighted_kappa(pairs):
    """Cohen's kappa with quadratic weights for the ordinal 0/1/2 scale."""
    n, levels = len(pairs), [int(s) for s in SCORES]
    weight = lambda i, j: 1 - (i - j) ** 2 / (len(levels) - 1) ** 2
    observed = sum(weight(int(a), int(b)) for a, b in pairs) / n
    first = {s: sum(int(a) == s for a, _ in pairs) / n for s in levels}
    second = {s: sum(int(b) == s for _, b in pairs) / n for s in levels}
    expected = sum(weight(i, j) * first[i] * second[j] for i in levels for j in levels)
    return None if expected == 1 else (observed - expected) / (1 - expected)


def load_ratings(folder, key):
    ratings = {}
    for rater in RATERS:
        sheet = {row["item_id"]: row for row in read_csv(folder / f"{rater}.csv")}
        if set(sheet) != set(key):
            raise ValueError(f"{rater}.csv must contain exactly the exported items.")
        for item_id, row in sheet.items():
            for criterion in CRITERIA:
                if key[item_id]["condition"] == "A" and criterion == "rastreabilidade":
                    continue
                score = row[criterion].strip()
                if score not in SCORES or not row[f"{criterion}_justificativa"].strip():
                    raise ValueError(f"{rater}.csv, {item_id}, {criterion}: "
                                     "use a score 0, 1 or 2 with a justification.")
        ratings[rater] = sheet
    return ratings


def merge(args):
    folder = args.results / "avaliacao"
    key = {row["item_id"]: row for row in read_csv(folder / "chave_anonimizacao.csv")}
    ratings = load_ratings(folder, key)
    first, second = (ratings[rater] for rater in RATERS)
    scored = lambda item_id, criterion: not (
        criterion == "rastreabilidade" and key[item_id]["condition"] == "A")

    agreement, individual, disagreements = [], [], []
    for criterion in CRITERIA:
        items = [i for i in sorted(key) if scored(i, criterion)]
        pairs = [(first[i][criterion].strip(), second[i][criterion].strip()) for i in items]
        kappa = weighted_kappa(pairs)
        agreement.append(dict(criterio=criterion, n=len(pairs),
                              concordancia_exata=f"{sum(a == b for a, b in pairs) / len(pairs):.4f}",
                              kappa_ponderado="" if kappa is None else f"{kappa:.4f}"))
        for item_id, (a, b) in zip(items, pairs):
            info = key[item_id]
            individual += [dict(item_id=item_id, query_id=info["query_id"], condition=info["condition"],
                                avaliador=rater, criterio=criterion, nota=score,
                                justificativa=ratings[rater][item_id][f"{criterion}_justificativa"].strip())
                           for rater, score in zip(RATERS, (a, b))]
            if a != b:
                disagreements.append(dict(
                    item_id=item_id, query_id=info["query_id"], condition=info["condition"],
                    criterio=criterion, nota_avaliador_1=a, nota_avaliador_2=b,
                    justificativa_avaliador_1=first[item_id][f"{criterion}_justificativa"].strip(),
                    justificativa_avaliador_2=second[item_id][f"{criterion}_justificativa"].strip(),
                    nota_consenso="", justificativa_consenso=""))
    write_csv(args.results / "rag_concordancia.csv", agreement)
    write_csv(folder / "avaliacoes_individuais.csv", individual)

    path = folder / "divergencias.csv"
    if disagreements:
        if path.exists():
            saved = {(r["item_id"], r["criterio"]): r for r in read_csv(path)}
            for row in disagreements:
                old = saved.get((row["item_id"], row["criterio"]))
                if old and (old["nota_avaliador_1"], old["nota_avaliador_2"]) == (
                        row["nota_avaliador_1"], row["nota_avaliador_2"]):
                    row["nota_consenso"] = old["nota_consenso"].strip()
                    row["justificativa_consenso"] = old["justificativa_consenso"].strip()
        write_csv(path, disagreements, delimiter=";")
        pending = [r for r in disagreements
                   if r["nota_consenso"] not in SCORES or not r["justificativa_consenso"]]
        if pending:
            print(f"Agreement written to rag_concordancia.csv. Fill nota_consenso and "
                  f"justificativa_consenso for {len(pending)} disagreement(s) in {path}, "
                  "then run merge again.")
            return
    elif path.exists():
        path.unlink()

    consensus = {(r["item_id"], r["criterio"]): r for r in disagreements}
    by_answer = {(info["query_id"], info["condition"]): item_id for item_id, info in key.items()}
    output = args.results / "rag_experiment.csv"
    rows = read_csv(output)
    for row in rows:
        item_id = by_answer[row["query_id"], row["condition"]]
        for criterion in CRITERIA:
            if not scored(item_id, criterion):
                row[criterion] = "N/A"
                row[f"{criterion}_justificativa"] = "Sem contexto externo fornecido."
            elif (item_id, criterion) in consensus:
                decided = consensus[item_id, criterion]
                row[criterion] = decided["nota_consenso"]
                row[f"{criterion}_justificativa"] = decided["justificativa_consenso"]
            else:
                row[criterion] = first[item_id][criterion].strip()
                row[f"{criterion}_justificativa"] = (
                    f"Avaliador 1: {first[item_id][criterion + '_justificativa'].strip()} "
                    f"Avaliador 2: {second[item_id][criterion + '_justificativa'].strip()}")
        row["avaliacao"] = METHOD
    write_csv(output, rows)
    print(f"Wrote final scores to {output} and agreement to rag_concordancia.csv.")


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("export", "merge"))
    parser.add_argument("dataset", type=Path, nargs="?", help="NFCorpus folder (export only)")
    parser.add_argument("--results", type=Path, default=Path("results/test"))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true", help="Overwrite existing rater sheets")
    args = parser.parse_args()
    if args.command == "export" and not args.dataset:
        parser.error("export needs the NFCorpus folder, e.g. data/nfcorpus.")
    try:
        (export if args.command == "export" else merge)(args)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
