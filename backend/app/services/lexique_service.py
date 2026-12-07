"""Lexique de neuropsychologie (thésaurus Loterre) : retrouver un terme et son explication."""

import json
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

LEXIQUE_PATH = Path(__file__).resolve().parent.parent / "data" / "lexique_neuropsy.json"


@dataclass(frozen=True)
class Terme:
    id: str
    fr: str
    en: str
    explication: str
    theme: str


def _normalize(text: str) -> str:
    """Minuscules, sans accents, apostrophes unifiées."""
    text = text.replace("’", "'").lower()
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text if not unicodedata.combining(c))


@lru_cache(maxsize=1)
def load_lexique() -> tuple[Terme, ...]:
    data = json.loads(LEXIQUE_PATH.read_text(encoding="utf-8"))
    return tuple(
        Terme(id=t[0], fr=t[1], en=t[2], explication=t[3], theme=theme["nom"])
        for theme in data["themes"]
        for t in theme["termes"]
    )


_PREFIXES = ("test de la ", "test des ", "test du ", "test de ", "test ")


def _labels(terme: Terme) -> set[str]:
    """Noms FR et EN normalisés, plus leur forme courte sans « test de la »."""
    labels = {_normalize(terme.fr), _normalize(terme.en)}
    for label in list(labels):
        for prefix in _PREFIXES:
            if label.startswith(prefix):
                labels.add(label[len(prefix):])
                break
    return labels


def find_terms(text: str) -> list[Terme]:
    """Termes du lexique cités dans un texte (nom FR ou EN), du plus long au plus court."""
    norm = f" {_normalize(text)} "
    found = []
    for terme in load_lexique():
        for label in _labels(terme):
            if f" {label} " in norm or (len(label) > 12 and label in norm):
                found.append(terme)
                break
    return sorted(found, key=lambda t: -len(t.fr))
