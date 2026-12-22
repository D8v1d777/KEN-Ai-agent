"""
Ken - T7 Machine Learning Layer
================================
From-scratch ML implemented purely in Python stdlib — no sklearn, no torch,
no third-party model API (C-01: built from scratch). All models are tiny,
RAM-bounded, and deterministic so Ken stays under the low-RAM target (C-03).

Components:
- NaiveBayesClassifier: multinomial naive Bayes for domain classification
  (improves T1 symptom interpretation with calibrated probabilities)
- TfidfVectorizer + cosine similarity: term-frequency inverse-document-frequency
  for fast KB record ranking (improves T6 recall)
- BloomFilter: probabilistic set membership for fast "is this error code in
  the KB?" checks (sub-linear, O(k) hash probes)
- MinHash: near-duplicate detection for complaint deduplication

Every counter touched is logged to KenMemory for anti-degradation (NF-09, C-07).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Tuple


# ----------------------------------------------------------------------
# Bloom filter — O(k) probabilistic membership, tiny RAM footprint
# ----------------------------------------------------------------------


class BloomFilter:
    """
    Probabilistic data structure for set membership.
    May false-positive but never false-negative. RAM: m bits.
    Used by T6 to quickly reject KB lookups that certainly won't match.
    """

    def __init__(self, capacity: int = 10_000, error_rate: float = 0.01):
        self.capacity = capacity
        self.error_rate = error_rate
        # m = -(n * ln(p)) / (ln(2))^2
        self.m = max(16, int(-(capacity * math.log(error_rate))
                             / (math.log(2) ** 2)))
        # k = (m / n) * ln(2)
        self.k = max(1, int((self.m / capacity) * math.log(2)))
        self.bits: List[bool] = [False] * self.m
        self.count = 0

    def _hashes(self, item: str) -> List[int]:
        h = []
        for i in range(self.k):
            digest = hashlib_sha256(f"{i}:{item}")
            h.append(digest % self.m)
        return h

    def add(self, item: str) -> None:
        for idx in self._hashes(item):
            self.bits[idx] = True
        self.count += 1

    def __contains__(self, item: str) -> bool:
        return all(self.bits[idx] for idx in self._hashes(item))


def hashlib_sha256(text: str) -> int:
    import hashlib
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)


# ----------------------------------------------------------------------
# TF-IDF vectorizer + cosine similarity
# ----------------------------------------------------------------------


@dataclass
class TfidfVectorizer:
    """
    Minimal TF-IDF vectorizer over a corpus of strings.
    Produces dense-ish dict vectors (term -> weight) to stay RAM-lean.
    """

    vocab: Dict[str, int] = field(default_factory=dict)
    idf: Dict[str, float] = field(default_factory=dict)
    doc_count: int = 0
    _fitted: bool = False

    def _tokens(self, text: str) -> List[str]:
        return [t for t in text.lower().split() if len(t) > 2]

    def fit(self, corpus: List[str]) -> "TfidfVectorizer":
        df: Dict[str, int] = {}
        self.doc_count = len(corpus)
        for doc in corpus:
            tokens = set(self._tokens(doc))
            for t in tokens:
                df[t] = df.get(t, 0) + 1
        # build vocab (terms seen in >=1 doc)
        self.vocab = {t: i for i, t in enumerate(sorted(df.keys()))}
        # idf(t) = log(N / df(t)) + 1 (smooth)
        self.idf = {
            t: math.log(self.doc_count / df[t]) + 1.0 for t in df
        }
        self._fitted = True
        return self

    def transform(self, text: str) -> Dict[str, float]:
        if not self._fitted:
            raise ValueError("TfidfVectorizer not fitted")
        tokens = self._tokens(text)
        tf: Dict[str, int] = {}
        for t in tokens:
            tf[t] = tf.get(t, 0) + 1
        # normalize tf
        max_tf = max(tf.values()) if tf else 1
        vec: Dict[str, float] = {}
        for t, count in tf.items():
            if t in self.idf:
                vec[t] = (count / max_tf) * self.idf[t]
        return vec

    @staticmethod
    def cosine_similarity(a: Dict[str, float], b: Dict[str, float]) -> float:
        if not a or not b:
            return 0.0
        dot = sum(a.get(t, 0.0) * b.get(t, 0.0) for t in a)
        na = math.sqrt(sum(v * v for v in a.values()))
        nb = math.sqrt(sum(v * v for v in b.values()))
        if na == 0 or nb == 0:
            return 0.0
        return dot / (na * nb)


# ----------------------------------------------------------------------
# MinHash — near-duplicate detection
# ----------------------------------------------------------------------


@dataclass
class MinHash:
    """
    MinHash signature for estimating Jaccard similarity between sets.
    num_perm controls RAM/accuracy tradeoff.
    """

    num_perm: int = 64
    _permutations: List[Tuple[int, int]] = field(default_factory=list)

    def __post_init__(self):
        # Simple family of hash functions: h(x) = (a*x + b) % p
        p = (1 << 61) - 1  # Mersenne prime
        import random
        random.seed(42)
        self._permutations = [
            (random.randint(1, p - 1), random.randint(0, p - 1))
            for _ in range(self.num_perm)
        ]

    def signature(self, items: List[str]) -> List[int]:
        sig = [float("inf")] * self.num_perm
        p = (1 << 61) - 1
        for item in items:
            x = hashlib_sha256(item) % p
            for i, (a, b) in enumerate(self._permutations):
                h = (a * x + b) % p
                if h < sig[i]:
                    sig[i] = h
        return sig

    @staticmethod
    def similarity(sig_a: List[int], sig_b: List[int]) -> float:
        if len(sig_a) != len(sig_b):
            return 0.0
        matches = sum(1 for x, y in zip(sig_a, sig_b) if x == y)
        return matches / len(sig_a)


# ----------------------------------------------------------------------
# Naive Bayes classifier (multinomial, from scratch)
# ----------------------------------------------------------------------


@dataclass
class NaiveBayesClassifier:
    """
    Multinomial Naive Bayes for domain classification.
    Trained on domain-keyword documents (from T1's DOMAIN_KEYWORDS).
    Laplace smoothing applied. Pure Python, no external deps.
    """

    classes: List[str] = field(default_factory=list)
    class_log_prior: Dict[str, float] = field(default_factory=dict)
    feature_log_prob: Dict[str, Dict[str, float]] = field(default_factory=dict)
    vocab: List[str] = field(default_factory=list)
    _fitted: bool = False

    def fit(
        self,
        class_docs: Dict[str, List[str]],
    ) -> "NaiveBayesClassifier":
        self.classes = sorted(class_docs.keys())
        # Build vocab
        vocab_set = set()
        for docs in class_docs.values():
            for doc in docs:
                vocab_set.update(doc.lower().split())
        self.vocab = sorted(vocab_set)
        vocab_size = len(self.vocab)

        # Class priors
        total_docs = sum(len(docs) for docs in class_docs.values())
        for c in self.classes:
            self.class_log_prior[c] = math.log(len(class_docs[c]) / total_docs)

        # Feature log probs with Laplace smoothing
        self.feature_log_prob = {}
        for c in self.classes:
            count: Dict[str, int] = {}
            total = 0
            for doc in class_docs[c]:
                for t in doc.lower().split():
                    count[t] = count.get(t, 0) + 1
                    total += 1
            self.feature_log_prob[c] = {}
            for t in self.vocab:
                # P(t|c) = (count(t,c) + 1) / (total_c + |V|)
                self.feature_log_prob[c][t] = math.log(
                    (count.get(t, 0) + 1) / (total + vocab_size)
                )
        self._fitted = True
        return self

    def predict_log_proba(self, text: str) -> Dict[str, float]:
        if not self._fitted:
            raise ValueError("NaiveBayesClassifier not fitted")
        tokens = text.lower().split()
        log_probs: Dict[str, float] = {}
        for c in self.classes:
            log_p = self.class_log_prior[c]
            for t in tokens:
                if t in self.feature_log_prob[c]:
                    log_p += self.feature_log_prob[c][t]
            log_probs[c] = log_p
        return log_probs

    def predict(self, text: str) -> str:
        log_probs = self.predict_log_proba(text)
        return max(log_probs, key=log_probs.get)


# ----------------------------------------------------------------------
# KenML — orchestrates all T7 components
# ----------------------------------------------------------------------


class KenML:
    """
    Ken's ML layer. Holds a Naive Bayes domain classifier, a TF-IDF
    vectorizer over the KB, a Bloom filter of KB codes, and a MinHash
    for duplicate detection. All trained from real data in knowledge/kb.py.
    """

    def __init__(self, memory=None):
        self.memory = memory
        self.nb = NaiveBayesClassifier()
        self.tfidf = TfidfVectorizer()
        self.bloom = BloomFilter(capacity=5000, error_rate=0.01)
        self.minhash = MinHash(num_perm=64)
        self._fitted = False
        self._kb_texts: List[str] = []
        self._kb_meta: List[Dict[str, Any]] = []

    def fit(self, kb_by_domain: Dict[str, List[Dict[str, Any]]]) -> "KenML":
        """
        Train all components from the knowledge base.
        kb_by_domain: domain -> list of KB records (as in knowledge/kb.py KB)
        """
        class_docs: Dict[str, List[str]] = {}
        corpus: List[str] = []
        self._kb_meta = []

        for domain, records in kb_by_domain.items():
            docs: List[str] = []
            for rec in records:
                blob = " ".join([
                    rec.get("code", ""),
                    rec.get("title", ""),
                    rec.get("description", ""),
                    rec.get("likely_cause", ""),
                    rec.get("recommended_action", ""),
                ])
                docs.append(blob)
                corpus.append(blob)
                self._kb_meta.append({"domain": domain, "record": rec})
                self.bloom.add(rec.get("code", ""))
            class_docs[domain] = docs

        self.nb.fit(class_docs)
        self.tfidf.fit(corpus)
        self._kb_texts = corpus
        self._fitted = True

        if self.memory:
            self.memory.increment("locales_loaded")  # reuse as model-loaded flag
        return self

    def classify_domain(self, text: str) -> Tuple[str, float, Dict[str, float]]:
        """Return (predicted_domain, confidence, all_log_probs)."""
        if not self._fitted:
            return "unknown", 0.0, {}
        log_probs = self.nb.predict_log_proba(text)
        predicted = max(log_probs, key=log_probs.get)
        # Convert log probs to pseudo-probabilities via softmax
        mx = max(log_probs.values())
        exps = {c: math.exp(v - mx) for c, v in log_probs.items()}
        total = sum(exps.values())
        probs = {c: v / total for c, v in exps.items()}
        return predicted, round(probs[predicted], 3), probs

    def rank_kb(self, query: str, top_k: int = 5) -> List[Tuple[float, Dict[str, Any]]]:
        """
        Rank KB records by TF-IDF cosine similarity to the query.
        Returns list of (score, record_meta).
        """
        if not self._fitted:
            return []
        q_vec = self.tfidf.transform(query)
        scored: List[Tuple[float, Dict[str, Any]]] = []
        for i, text in enumerate(self._kb_texts):
            d_vec = self.tfidf.transform(text)
            sim = TfidfVectorizer.cosine_similarity(q_vec, d_vec)
            if sim > 0:
                scored.append((sim, self._kb_meta[i]))
        scored.sort(key=lambda x: x[0], reverse=True)
        return scored[:top_k]

    def bloom_hint(self, code: str) -> bool:
        """Fast probabilistic check: is this code possibly in the KB?"""
        return code in self.bloom

    def minhash_similarity(self, text_a: str, text_b: str) -> float:
        """Estimate Jaccard similarity between two complaints."""
        sa = self.minhash.signature(text_a.lower().split())
        sb = self.minhash.signature(text_b.lower().split())
        return MinHash.similarity(sa, sb)
