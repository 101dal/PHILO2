#!/usr/bin/env python3
"""Point d'entrée : reconstruit `anki/philosophie.apkg` depuis les données.

Usage :
    python anki/build_philosophie.py            # valide puis génère le .apkg
    python anki/build_philosophie.py --check    # validation seule (pas d'export)

Dépendance : genanki  (pip install genanki)
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from philo_build.builder import build  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Génère la base Anki de philosophie.")
    parser.add_argument(
        "--check",
        action="store_true",
        help="valide les données sans écrire le fichier .apkg",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="n'affiche que les erreurs (pas le rapport détaillé)",
    )
    args = parser.parse_args()

    report = build(validate_only=args.check, verbose=not args.quiet)

    if args.check:
        print("\nValidation seule : aucun fichier écrit.")
    elif report.get("built"):
        print("Importable dans Anki : Fichier > Importer.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
