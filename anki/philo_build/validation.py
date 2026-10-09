"""Validation et normalisation de la base avant génération.

Le but est de produire un rapport clair AVANT d'écrire le .apkg :
erreurs bloquantes (identifiants manquants/dupliqués, champs vides, deck
hors hiérarchie, HTML suspect) et avertissements (tags non normalisés,
champs inconnus, doublons probables).
"""

from __future__ import annotations

import re
from collections import Counter
from html.parser import HTMLParser

from .loader import REQUIRED_FIELDS

ID_RE = re.compile(r"^[a-z0-9][a-z0-9\-_]*$")
TAG_RE = re.compile(r"^[a-z0-9]+(_[a-z0-9]+)*$")
DECK_ROOT = "Philosophie"

# Balises autorisées dans le contenu (HTML simple, compatible Anki).
ALLOWED_TAGS = {
    "strong", "em", "b", "i", "u", "ul", "ol", "li", "p", "br", "table",
    "thead", "tbody", "tr", "th", "td", "blockquote", "span", "div", "hr",
    "code", "sub", "sup",
}


class _TagAudit(HTMLParser):
    """Vérifie l'équilibre des balises et l'absence de balises interdites."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.errors: list[str] = []
        self.unknown: set[str] = set()

    def handle_starttag(self, tag, attrs):
        if tag not in ALLOWED_TAGS:
            self.unknown.add(tag)
        if tag in {"br", "hr"}:
            return
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in {"br", "hr"}:
            return
        if not self.stack:
            self.errors.append(f"fermeture orpheline </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"balise non fermée <{self.stack.pop()}>")
            self.stack.pop()
        else:
            self.errors.append(f"fermeture orpheline </{tag}>")


def _audit_html(value: str) -> list[str]:
    parser = _TagAudit()
    parser.feed(value)
    problems = list(parser.errors)
    problems += [f"balise non fermée <{t}>" for t in parser.stack]
    problems += [f"balise inconnue/interdite <{t}>" for t in sorted(parser.unknown)]
    return problems


def _front_value(note: dict) -> str:
    fronts, _ = REQUIRED_FIELDS.get(note["model"], ([], []))
    parts = [note["fields"].get(f, "") for f in fronts]
    return " || ".join(p.strip().lower() for p in parts if p and p.strip())


def validate_notes(notes: list[dict], models: dict) -> tuple[list[str], list[str], dict]:
    """Retourne (erreurs, avertissements, statistiques)."""
    errors: list[str] = []
    warnings: list[str] = []

    ids = [n["id"] for n in notes]
    for dup, count in Counter(ids).items():
        if count > 1:
            errors.append(f"identifiant dupliqué ({count}×) : {dup!r}")

    fronts: Counter = Counter()
    decks: Counter = Counter()
    model_counts: Counter = Counter()

    for note in notes:
        nid = note["id"] or "<sans id>"
        model_name = note["model"]

        if not note["id"] or not ID_RE.match(note["id"]):
            errors.append(
                f"[{nid}] identifiant invalide (attendu : minuscules, chiffres, "
                f"'-' ou '_') : {note['id']!r}"
            )

        if model_name not in models:
            errors.append(f"[{nid}] modèle inconnu : {model_name!r}")
            continue

        if not note["deck"]:
            errors.append(f"[{nid}] aucun deck défini")
        elif not note["deck"].startswith(DECK_ROOT):
            errors.append(
                f"[{nid}] deck hors hiérarchie « {DECK_ROOT}::… » : {note['deck']!r}"
            )
        else:
            decks[note["deck"]] += 1

        model_counts[model_name] += 1

        known_fields = {f["name"] for f in models[model_name].fields}
        for extra in set(note["fields"]) - known_fields:
            warnings.append(f"[{nid}] champ inconnu pour le modèle {model_name} : {extra!r}")

        fronts_required, backs_required = REQUIRED_FIELDS[model_name]
        for field in fronts_required + backs_required:
            if not note["fields"].get(field, "").strip():
                errors.append(f"[{nid}] champ obligatoire vide : {field!r}")

        for field, value in note["fields"].items():
            if value and field in known_fields:
                for problem in _audit_html(value):
                    errors.append(f"[{nid}] HTML ({field}) : {problem}")

        for tag in note["tags"]:
            if not TAG_RE.match(tag):
                warnings.append(f"[{nid}] tag non normalisé : {tag!r}")

        front = _front_value(note)
        if front:
            fronts[(model_name, front)] += 1

    for (model_name, front), count in fronts.items():
        if count > 1:
            warnings.append(
                f"doublon probable ({count}×, modèle {model_name}) : « {front[:80]} »"
            )

    stats = {
        "notes": len(notes),
        "decks": dict(sorted(decks.items())),
        "models": dict(sorted(model_counts.items())),
    }
    return errors, warnings, stats
