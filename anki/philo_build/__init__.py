"""Package de construction de la base Anki de philosophie.

Modules :
    models     : modèles de notes genanki + CSS embarqué (mode clair/sombre)
    loader     : chargement des données sources JSON
    validation : contrôle de cohérence avant génération
    builder    : construction des decks/notes et export du .apkg
"""

__all__ = ["models", "loader", "validation", "builder"]
