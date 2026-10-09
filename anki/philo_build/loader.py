"""Chargement des données sources (JSON) et normalisation légère.

Format d'un fichier source :

    {
      "defaults": {"deck": "Philosophie::...", "tags": ["philosophie"], "model": "Basic"},
      "notes": [
        {
          "id": "art-definition-001",          # identifiant STABLE, unique
          "model": "Concept",                   # optionnel (défaut du fichier)
          "deck": "Philosophie::Notion::Art",   # optionnel (défaut du fichier)
          "tags": ["notion", "notion_art"],     # ajoutés aux tags par défaut
          "fields": {"Concept": "...", "Définition": "..."}
        }
      ]
    }

Le chargeur ne juge pas le contenu : il rassemble, applique les valeurs par
défaut et garantit la présence des clés attendues. La validation est faite
dans `validation.py`.
"""

from __future__ import annotations

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# Champs obligatoires par modèle (au moins un des champs de la liste "front").
REQUIRED_FIELDS = {
    "Basic": (["Question"], ["Réponse"]),
    "Concept": (["Concept"], ["Définition"]),
    "Citation": (["Citation"], ["Auteur", "Œuvre"]),
    "Auteur": (["Question"], ["Réponse"]),
    "Oeuvre": (["Question"], ["Réponse"]),
}


def _iter_source_files(data_dir: Path) -> list[Path]:
    return sorted(p for p in data_dir.rglob("*.json") if p.is_file())


def load_notes(data_dir: Path | None = None) -> list[dict]:
    """Charge tous les fichiers JSON de données et retourne une liste de notes."""
    data_dir = data_dir or DATA_DIR
    notes: list[dict] = []

    for path in _iter_source_files(data_dir):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:  # pragma: no cover - message clair
            raise ValueError(f"JSON invalide dans {path} : {exc}") from exc

        defaults = payload.get("defaults", {})
        default_deck = defaults.get("deck")
        default_model = defaults.get("model", "Basic")
        default_tags = list(defaults.get("tags", []))
        source_rel = str(path.relative_to(data_dir))

        for raw in payload.get("notes", []):
            note = {
                "id": raw.get("id"),
                "model": raw.get("model", default_model),
                "deck": raw.get("deck", default_deck),
                "tags": _merge_tags(default_tags, raw.get("tags", [])),
                "fields": dict(raw.get("fields", {})),
                "sort": raw.get("sort"),
                "source": source_rel,
            }
            notes.append(note)

    return notes


def _merge_tags(base: list[str], extra: list[str]) -> list[str]:
    seen: list[str] = []
    for tag in list(base) + list(extra):
        if tag and tag not in seen:
            seen.append(tag)
    return seen
