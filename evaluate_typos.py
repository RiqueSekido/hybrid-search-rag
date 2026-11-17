"""Tune spelling correction on dev and evaluate ten deterministic test corruptions."""

import argparse
from collections import Counter
import csv
import json
import re
from statistics import mean
from pathlib import Path

from bm25 import BM25Model
from evaluate_lexical import rank_top_100
from evaluation import evaluate_at_10
from nfcorpus import load_document_texts, load_queries
from preprocessing import ENGLISH_STOPWORDS, PREPROCESSING_CONFIGS, TextPreprocessor
from spelling import SpellingCorrector


ERROR_TYPES = ("insercao", "remocao", "substituicao", "transposicao")
THRESHOLDS = (0.2, 0.3, 0.4)


def corrupt(word, kind, vocabulary):
    for position in range(1, len(word) - 1):
        if kind == "remocao":
            variants = [word[:position] + word[position + 1:]]
        elif kind == "transposicao":
            variants = [word[:position] + word[position + 1] + word[position] + word[position + 2:]]
        elif kind == "insercao":
            variants = [word[:position] + letter + word[position:] for letter in "zxq"]
        else:
            variants = [word[:position] + letter + word[position + 1:] for letter in "zxq"]
        for variant in variants:
            if variant != word and variant not in vocabulary:
                return variant
    return None


def select_cases(queries, qrels, score, vocabulary, count):
    cases = []
    for query_id in sorted(queries):
        original = queries[query_id]
        original_ndcg = score(original, qrels[query_id])
        if original_ndcg <= 0:
            continue
        kind = ERROR_TYPES[len(cases) % len(ERROR_TYPES)]
        matches = sorted(re.finditer(r"[a-z]+", original.lower()),
                         key=lambda match: (-len(match.group()), match.start()))
        for match in matches:
            word = match.group()
            if len(word) < 5 or word in ENGLISH_STOPWORDS or word not in vocabulary:
                continue
            typo = corrupt(word, kind, vocabulary)
            if typo:
                changed = original[:match.start()] + typo + original[match.end():]
                cases.append((query_id, original, changed, kind, word, typo, original_ndcg))
                break
        if len(cases) == count:
            return cases
    raise ValueError(f"Could not find {count} eligible queries.")


def evaluate_cases(cases, qrels, corrector, threshold, score):
    rows = []
    for query_id, original, changed, kind, word, typo, original_ndcg in cases:
        corrected = re.sub(
            r"[a-zA-Z]+",
            lambda match: corrector.correct(match.group().lower(), threshold),
            changed,
        )
        erroneous = score(changed, qrels[query_id])
        repaired = score(corrected, qrels[query_id])
        loss = original_ndcg - erroneous
        rows.append(dict(
            query_id=query_id, query_original=original, query_erro=changed,
            query_corrigida=corrected, tipo_erro=kind,
            termo_original=word, termo_erro=typo,
            NDCG10_original=original_ndcg, NDCG10_erro=erroneous,
            NDCG10_corrigida=repaired,
            recuperacao=(repaired - erroneous) / loss if loss > 0 else "",
            status="perda_observada" if loss > 0 else "erro_nao_reduziu_desempenho",
        ))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    args = parser.parse_args()
    preprocessor = TextPreprocessor(PREPROCESSING_CONFIGS[0])
    documents = {key: preprocessor.process(text)
                 for key, text in load_document_texts(args.dataset).items()}
    frequencies = Counter(token for tokens in documents.values() for token in tokens)
    corrector = SpellingCorrector(frequencies, frequencies)
    model = BM25Model().fit(documents)
    doc_ids = sorted(documents)

    def score(query, judgments):
        ranking = rank_top_100(model, preprocessor.process(query), doc_ids)
        return evaluate_at_10([item.document_id for item in ranking], judgments).NDCG10

    dev_queries, dev_qrels = load_queries(args.dataset, "dev")
    dev_cases = select_cases(dev_queries, dev_qrels, score, corrector.vocabulary, 30)
    experiments = {
        threshold: evaluate_cases(dev_cases, dev_qrels, corrector, threshold, score)
        for threshold in THRESHOLDS
    }
    means = {threshold: mean(row["NDCG10_corrigida"] for row in rows)
             for threshold, rows in experiments.items()}
    threshold = max(THRESHOLDS, key=lambda value: means[value])

    test_queries, test_qrels = load_queries(args.dataset, "test")
    test_cases = select_cases(test_queries, test_qrels, score, corrector.vocabulary, 10)
    rows = evaluate_cases(test_cases, test_qrels, corrector, threshold, score)
    for split, results, filename in (
        ("dev", experiments[threshold], "typo_dev_experiment.csv"),
        ("test", rows, "typo_experiment.csv"),
    ):
        output = Path("results") / split
        output.mkdir(parents=True, exist_ok=True)
        with (output / filename).open("w", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=list(results[0]))
            writer.writeheader()
            writer.writerows(results)
    config = dict(
        split="dev", kgram_size=2, threshold=threshold,
        corrected_ndcg10_by_threshold=means, dev_queries=30,
        max_edit_distance=2, edit_distance="Levenshtein",
        tie_break="edit distance, descending Jaccard, descending corpus TF, word",
        selection="Sorted query ID; original NDCG10 > 0; longest known non-stopword; cyclic error type",
    )
    Path("results/dev/spelling_config.json").write_text(
        json.dumps(config, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Selected Jaccard threshold: {threshold}; dev scores: {means}")
    for name in ("original", "erro", "corrigida"):
        print(f"test {name}: {mean(row['NDCG10_' + name] for row in rows):.6f}")
    recoveries = [row["recuperacao"] for row in rows if row["recuperacao"] != ""]
    print(f"Queries with observed loss: {len(recoveries)}/10")
    if recoveries:
        print(f"Mean per-query recovery: {mean(recoveries):.4f}")


if __name__ == "__main__":
    main()
