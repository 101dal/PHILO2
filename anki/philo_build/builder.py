"""Construction de la base Anki : decks, notes, médias, export .apkg.

Étapes séparées et déterministes :
    1. chargement des données sources          (loader)
    2. validation / rapport                    (validation)
    3. création des modèles                    (models)
    4. création des decks (ids déterministes)
    5. création des notes (guid stable = id)
    6. gestion des médias
    7. export du fichier .apkg
"""

from __future__ import annotations

import hashlib
import re
from pathlib import Path

import genanki

from .loader import DATA_DIR, load_notes
from .models import build_models
from .validation import validate_notes

ANKI_DIR = Path(__file__).resolve().parent.parent
MEDIA_DIR = ANKI_DIR / "media"
OUTPUT_FILE = ANKI_DIR / "philosophie.apkg"

MEDIA_RE = re.compile(r"""(?:src|href)=['"]([^'"]+)['"]|\[sound:([^\]]+)\]""")


def deck_id(name: str) -> int:
    """Identifiant de deck stable et déterministe (48 bits, < 2^63)."""
    digest = hashlib.sha256(f"philosophie::{name}".encode("utf-8")).hexdigest()
    return int(digest[:12], 16)


def _referenced_media(notes: list[dict]) -> set[str]:
    refs: set[str] = set()
    for note in notes:
        for value in note["fields"].values():
            for match in MEDIA_RE.finditer(value or ""):
                name = match.group(1) or match.group(2)
                if name and not name.startswith(("http://", "https://", "data:")):
                    refs.add(Path(name).name)
    return refs


def collect_media(notes: list[dict]) -> tuple[list[str], list[str]]:
    """Retourne (fichiers média à empaqueter, erreurs de média manquant)."""
    errors: list[str] = []
    referenced = _referenced_media(notes)
    files: list[str] = []
    for name in sorted(referenced):
        path = MEDIA_DIR / name
        if not path.is_file():
            errors.append(f"média référencé mais introuvable : {path}")
        else:
            files.append(str(path))
    return files, errors


def build(validate_only: bool = False, verbose: bool = True) -> dict:
    """Construit (ou valide seulement) la base et retourne un rapport."""
    models = build_models()
    notes = load_notes(DATA_DIR)

    errors, warnings, stats = validate_notes(notes, models)
    media_files, media_errors = collect_media(notes)
    errors.extend(media_errors)

    report = {
        "errors": errors,
        "warnings": warnings,
        "stats": stats,
        "media": [Path(p).name for p in media_files],
        "output": str(OUTPUT_FILE),
        "built": False,
    }

    if verbose:
        _print_report(report)

    if errors:
        raise SystemExit(f"{len(errors)} erreur(s) : génération annulée.")
    if validate_only:
        return report

    decks: dict[str, genanki.Deck] = {}
    for note in notes:
        name = note["deck"]
        if name not in decks:
            decks[name] = genanki.Deck(deck_id(name), name)

    for note in notes:
        model = models[note["model"]]
        ordered_fields = [note["fields"].get(f["name"], "") for f in model.fields]
        genanki_note = genanki.Note(
            model=model,
            fields=ordered_fields,
            tags=note["tags"],
            guid=note["id"],  # identifiant STABLE : met à jour au lieu de dupliquer
        )
        decks[note["deck"]].add_note(genanki_note)

    package = genanki.Package(list(decks.values()))
    if media_files:
        package.media_files = media_files
    package.write_to_file(str(OUTPUT_FILE))

    report["built"] = True
    report["output_size"] = OUTPUT_FILE.stat().st_size
    report["decks_written"] = len(decks)
    report["notes_written"] = len(notes)

    if verbose:
        print(
            f"\n✓ Généré : {OUTPUT_FILE} "
            f"({report['output_size']} octets, "
            f"{report['decks_written']} decks, {report['notes_written']} notes)"
        )
    return report


def _print_report(report: dict) -> None:
    stats = report["stats"]
    print("=" * 68)
    print("RAPPORT DE CONSTRUCTION — Base Anki Philosophie")
    print("=" * 68)
    print(f"Notes       : {stats['notes']}")
    print(f"Modèles     : {', '.join(f'{k}={v}' for k, v in stats['models'].items())}")
    print(f"Décks       : {len(stats['decks'])}")
    for deck, count in stats["decks"].items():
        print(f"  - {deck}  ({count})")
    if report["media"]:
        print(f"Médias      : {', '.join(report['media'])}")
    if report["warnings"]:
        print(f"\nAvertissements ({len(report['warnings'])}) :")
        for warning in report["warnings"]:
            print(f"  ⚠ {warning}")
    if report["errors"]:
        print(f"\nErreurs ({len(report['errors'])}) :")
        for error in report["errors"]:
            print(f"  ✗ {error}")
    print("=" * 68)
