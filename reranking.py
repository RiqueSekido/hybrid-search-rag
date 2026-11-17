"""Rerank the hybrid top 50 with a pretrained cross-encoder."""

from hybrid import HybridResult


MODEL_ID = "cross-encoder/ms-marco-MiniLM-L6-v2"
MODEL_REVISION = "233902d25c440f23af6f7d6e94d2946bac0bee0a"
MAX_INPUT_TOKENS = 512
TOP_K = 50


class CrossEncoderReranker:
    def __init__(self, revision, batch_size):
        from sentence_transformers import CrossEncoder

        self.encoder = CrossEncoder(MODEL_ID, revision=revision, max_length=MAX_INPUT_TOKENS)
        self.batch_size = batch_size

    def rerank(self, query, ranking, documents):
        candidates = ranking[:TOP_K]
        if not candidates:
            return list(ranking), 0

        texts = [documents[result.document_id] for result in candidates]
        lengths = self.encoder.tokenizer(
            [query] * len(texts), texts, truncation=False, return_length=True, verbose=False
        )["length"]
        truncated = sum(length > MAX_INPUT_TOKENS for length in lengths)
        scores = self.encoder.predict(
            list(zip([query] * len(texts), texts)),
            batch_size=self.batch_size,
            show_progress_bar=False,
        )
        scored = [
            HybridResult(result.document_id, float(score))
            for result, score in zip(candidates, scores, strict=True)
        ]
        scored.sort(key=lambda result: -result.score)
        return scored + ranking[TOP_K:], truncated
