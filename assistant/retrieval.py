"""Rank handbook passages by the words they share with a question."""

import math
import re
from collections import Counter
from dataclasses import dataclass

from .passages import Passage


STOP_WORDS = set(
    "a an the is are was were do does did i my me we our what which "
    "how much many can could would should to of for in on at by with".split()
)

ALIASES = {
    "leaves": "leave",
    "wfh": "work from home",
    "ram": "memory",
    "lodging": "hotel",
    "dropped": "drop",
    "laptop": "laptop equipment",
}


def _terms(text: str) -> set[str]:
    text = text.lower()
    text = re.sub(r"\bhow\s+long\b", " ", text)
    text = re.sub(r"\bdrop[\s-]+off\b", "drop", text)

    terms = set()
    for word in re.findall(r"[a-z0-9]+", text):
        if word in {"get", "gets"}:
            continue
        terms.update(ALIASES.get(word, word).split())

    return terms - STOP_WORDS


@dataclass(frozen=True)
class SearchResult:
    passage: Passage
    score: float
    coverage: float


def search(question: str, passages: list[Passage], limit: int = 3) -> list[SearchResult]:
    query = _terms(question)
    if not query or not passages or limit <= 0:
        return []

    documents = []
    frequency = Counter()

    for passage in passages:
        heading = _terms(passage.citation)
        body = _terms(passage.text)
        documents.append((passage, heading, body))
        frequency.update(heading | body)

    weights = {
        term: math.log1p(len(passages) / (1 + frequency[term]))
        for term in query
    }
    total_weight = sum(weights.values())
    results = []

    for passage, heading, body in documents:
        matched = query & (heading | body)
        if not matched:
            continue

        matched_weight = sum(weights[term] for term in matched)
        heading_bonus = 0.5 * sum(weights[term] for term in query & heading)
        results.append(
            SearchResult(
                passage=passage,
                score=matched_weight + heading_bonus,
                coverage=matched_weight / total_weight,
            )
        )

    results.sort(key=lambda result: result.score, reverse=True)
    return results[:limit]