"""EM and token-level F1 (SQuAD-style), made safe for Hindi/Tamil.

Normalisation: lowercase, strip Unicode punctuation, drop English articles,
collapse whitespace. Combining marks (matras, vowel signs) are kept.
"""
import re
import unicodedata
from collections import Counter
from typing import Iterable


def normalize(text: str) -> str:
    text = unicodedata.normalize("NFC", text.lower())
    text = "".join(ch for ch in text if not unicodedata.category(ch).startswith("P"))
    text = re.sub(r"\b(a|an|the)\b", " ", text)
    return " ".join(text.split())


def exact_match(pred: str, golds: Iterable[str]) -> float:
    p = normalize(pred)
    return float(any(p == normalize(g) for g in golds))


def _f1(pred: str, gold: str) -> float:
    p, g = normalize(pred).split(), normalize(gold).split()
    if not p or not g:
        return float(p == g)
    common = Counter(p) & Counter(g)
    overlap = sum(common.values())
    if overlap == 0:
        return 0.0
    precision, recall = overlap / len(p), overlap / len(g)
    return 2 * precision * recall / (precision + recall)


def f1_score(pred: str, golds: Iterable[str]) -> float:
    return max(_f1(pred, g) for g in golds)
