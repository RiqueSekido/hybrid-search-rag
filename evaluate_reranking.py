"""Evaluate cross-encoder reranking on the NFCorpus dev split."""

import argparse
import json
from importlib.metadata import version
from pathlib import Path
from statistics import mean
from time import perf_counter

from evaluate_hybrid import load_rankings
from evaluation import evaluate_at_10
from nfcorpus import load_document_texts, load_queries
from reporting import export_metrics, export_rankings
from reranking import MAX_INPUT_TOKENS, MODEL_ID, MODEL_REVISION, TOP_K, CrossEncoderReranker


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--results", type=Path)
    parser.add_argument("--split", choices=("dev", "test"), default="dev")
    parser.add_argument("--revision", default=MODEL_REVISION, help="Hugging Face model revision")
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--limit", type=int, help="Run a smoke test without exporting files")
    args = parser.parse_args()
    args.results = args.results or Path("results") / args.split
    if args.batch_size < 1 or (args.limit is not None and args.limit < 1):
        parser.error("--batch-size and --limit must be positive.")

    try:
        queries, qrels = load_queries(args.dataset, args.split)
        query_ids = sorted(queries)
        inputs = {
            name: load_rankings(args.results / f"results_{name}.csv", query_ids)
            for name in ("lexical", "semantic", "hybrid")
        }
        documents = load_document_texts(args.dataset)
        reranker = CrossEncoderReranker(args.revision, args.batch_size)
        rankings = {}
        times = []
        truncated = 0
        for index, query_id in enumerate(query_ids[:args.limit], start=1):
            start = perf_counter()
            result, count = reranker.rerank(queries[query_id], inputs["hybrid"][query_id], documents)
            times.append(perf_counter() - start)
            rankings[query_id] = result
            truncated += count
            if index % 25 == 0:
                print(f"Reranked {index} queries", flush=True)

        metrics = {
            name: {
                q: evaluate_at_10([row.document_id for row in ranking[q][:10]], qrels[q])
                for q in rankings
            }
            for name, ranking in {**inputs, "reranking": rankings}.items()
        }
        config = reranker.encoder.config
        metadata = {
            "split": args.split,
            "model": MODEL_ID,
            "revision": getattr(config, "_commit_hash", None) or args.revision,
            "sentence_transformers": version("sentence-transformers"),
            "max_input_tokens": MAX_INPUT_TOKENS,
            "batch_size": args.batch_size,
            "device": str(reranker.encoder.device),
            "queries": len(rankings),
            "scored_pairs": sum(min(TOP_K, len(ranking)) for ranking in rankings.values()),
            "truncated_pairs": truncated,
            "mean_query_ms": mean(times) * 1000,
        }
        if args.limit is None:
            export_rankings(args.results, "reranking", rankings, qrels)
            export_metrics(args.results, metrics)
            (args.results / "reranking_metadata.json").write_text(
                json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
            )
    except (OSError, ValueError, KeyError, ImportError) as error:
        parser.error(str(error))

    print(f"{'Model':<12} {'P@10':>9} {'Recall@10':>9} {'MAP@10':>9} {'NDCG@10':>9}")
    for name, rows in metrics.items():
        averages = [mean(getattr(row, field) for row in rows.values())
                    for field in ("P10", "R10", "AP10", "NDCG10")]
        print(f"{name:<12} " + " ".join(f"{value:9.6f}" for value in averages))
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
