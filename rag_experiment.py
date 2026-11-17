"""Prepare and optionally generate the paired NFCorpus RAG experiment."""

import argparse
import csv
import json
import os
import random
from time import sleep
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from evaluate_hybrid import load_rankings
from nfcorpus import load_document_texts, load_queries


EXPECTED_IDS = (
    "PLAIN-68", "PLAIN-2450", "PLAIN-153", "PLAIN-2850", "PLAIN-2750",
    "PLAIN-270", "PLAIN-2470", "PLAIN-2430", "PLAIN-238", "PLAIN-3342",
)
CRITERIA = ("fidelidade", "completude", "utilidade", "rastreabilidade")


def prepare(dataset, ranking_path):
    queries, qrels = load_queries(dataset, "test")
    candidates = [q for q in sorted(queries) if queries[q].strip().endswith("?")]
    selected = random.Random(42).sample(candidates, 10)
    if tuple(selected) != EXPECTED_IDS:
        raise ValueError("The sample differs from the ten questions in the specification.")

    rankings = load_rankings(ranking_path, queries)
    documents = load_document_texts(dataset)
    rows, metrics = [], []
    for query_id in selected:
        question = queries[query_id]
        doc_ids = [item.document_id for item in rankings[query_id][:5]]
        context = "\n\n".join(f"[{doc_id}]\n{documents[doc_id]}" for doc_id in doc_ids)
        prompt = (
            "Answer in English based on the documents below. Cite the doc_ids that "
            "support your claims. State explicitly if the evidence is insufficient.\n\n"
            f"Question: {question}\n\nDocuments:\n{context}"
        )
        for condition, ids, text in (("A", [], question), ("B", doc_ids, prompt)):
            row = dict(query_id=query_id, query=question, condition=condition,
                       context_doc_ids=json.dumps(ids), prompt=text, answer="")
            for criterion in CRITERIA:
                row[criterion] = ""
                row[f"{criterion}_justificativa"] = ""
            if condition == "A":
                row["rastreabilidade"] = "N/A"
                row["rastreabilidade_justificativa"] = "Sem contexto externo fornecido."
            rows.append(row)

        relevant = {d for d, grade in qrels[query_id].items() if grade > 0}
        hits = len(relevant.intersection(doc_ids))
        metrics.append(dict(query_id=query_id, P5=hits / 5,
                            R5=hits / len(relevant) if relevant else 0.0, Hit5=int(hits > 0)))
    return rows, metrics


def load_api_key():
    token = os.getenv("RAG_API_KEY")
    if token:
        return token
    dotenv = Path(__file__).with_name(".env")
    if dotenv.is_file():
        for line in dotenv.read_text(encoding="utf-8-sig").splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "RAG_API_KEY":
                return value.strip().strip('"').strip("'")
    return None


def generate(endpoint, model, token, prompt, max_tokens):
    payload = dict(
        model=model, messages=[{"role": "user", "content": prompt}],
        temperature=0, max_tokens=max_tokens,
    )
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = Request(endpoint, data=json.dumps(payload).encode(), headers=headers)
    for attempt in range(4):
        try:
            with urlopen(request, timeout=180) as response:
                result = json.load(response)
            break
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise
            retry_after = error.headers.get("Retry-After", "")
            sleep(max(5 * 2**attempt, int(retry_after) if retry_after.isdigit() else 0))
    choice = result["choices"][0]
    answer = choice["message"]["content"]
    if not isinstance(answer, str) or not answer.strip():
        raise ValueError("The model returned an empty answer.")
    return answer, result.get("model"), result.get("usage"), choice.get("finish_reason")


def write_csv(path, rows):
    temporary = path.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8", newline="") as target:
        writer = csv.DictWriter(target, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    temporary.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--results", type=Path, default=Path("results/test"))
    parser.add_argument("--endpoint", help="Full chat completions endpoint")
    parser.add_argument("--model")
    parser.add_argument("--max-tokens", type=int, default=1024)
    parser.add_argument("--delay", type=float, default=0, help="Seconds between requests")
    parser.add_argument("--resume", action="store_true", help="Resume saved answers with the same model and settings")
    args = parser.parse_args()
    if args.delay < 0:
        parser.error("--delay must be nonnegative.")
    if bool(args.endpoint) != bool(args.model) or args.max_tokens <= 0:
        parser.error("Provide both --endpoint and --model, with a positive --max-tokens.")

    try:
        rows, metrics = prepare(args.dataset, args.results / "results_reranking.csv")
        write_csv(args.results / "rag_retrieval_metrics.csv", metrics)
        if not args.endpoint:
            write_csv(args.results / "rag_prompts.csv", rows)
            print("Prepared 20 prompts and retrieval metrics for 10 questions.")
            return

        output = args.results / "rag_experiment.csv"
        if output.exists():
            parser.error(f"Move {output} before starting a new run.")
        metadata = dict(model=args.model, temperature=0, max_tokens=args.max_tokens,
                        language="English", generations=[])
        progress = args.results / "rag_generation_progress.csv"
        metadata_path = args.results / "rag_generation_metadata.json"
        if args.resume:
            with progress.open(encoding="utf-8", newline="") as source:
                saved = list(csv.DictReader(source))
            if len(saved) != len(rows) or any(
                any(old[field] != row[field] for field in ("query_id", "condition", "prompt"))
                for old, row in zip(saved, rows)
            ):
                raise ValueError("Saved prompts differ from the current experiment.")
            if metadata_path.exists():
                previous = json.loads(metadata_path.read_text(encoding="utf-8"))
                if any(previous[key] != metadata[key] for key in ("model", "temperature", "max_tokens", "language")):
                    raise ValueError("Resume with the original generation settings.")
                metadata = previous
            else:
                metadata["generations"] = [
                    dict(query_id=row["query_id"], condition=row["condition"], usage=None)
                    for row in saved if row["answer"]
                ]
            rows = saved
        elif progress.exists():
            raise ValueError("Saved answers exist. Use --resume with the original settings.")
        token = load_api_key()
        for index, row in enumerate(rows):
            if row["answer"]:
                continue
            if index and args.delay:
                sleep(args.delay)
            answer, resolved_model, usage, reason = generate(
                args.endpoint, args.model, token, row["prompt"], args.max_tokens
            )
            row["answer"] = answer
            metadata["generations"].append(dict(
                query_id=row["query_id"], condition=row["condition"],
                model=resolved_model, usage=usage, finish_reason=reason,
            ))
            write_csv(progress, rows)
            metadata_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
            print(f"Generated {row['query_id']} {row['condition']}", flush=True)
        (args.results / "rag_generation_metadata.json").write_text(
            json.dumps(metadata, indent=2) + "\n", encoding="utf-8"
        )
        (args.results / "rag_generation_progress.csv").replace(output)
    except (OSError, ValueError, KeyError, IndexError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
