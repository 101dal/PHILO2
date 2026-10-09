"""Modèles de notes Anki (genanki) et CSS embarqué.

Règle de conception :
    - Les identifiants de modèles sont FIXES : ne jamais les modifier, sous
      peine de créer de nouveaux types de notes à l'import dans Anki.
    - Le CSS est centralisé ici et embarqué dans chaque modèle.
    - Aucune couleur de texte principale n'est imposée : la couleur du texte
      est héritée du thème Anki (toujours lisible). Les distinctions de blocs
      reposent sur des libellés explicites + une bordure colorée + un fond
      gris translucide, lisibles en mode clair comme en mode sombre.
"""

from __future__ import annotations

import genanki

# --------------------------------------------------------------------------
# Identifiants stables des modèles (ne jamais les changer)
# --------------------------------------------------------------------------
MODEL_IDS = {
    "Basic": 1741000001,
    "Concept": 1741000002,
    "Citation": 1741000003,
    "Auteur": 1741000004,
    "Oeuvre": 1741000005,
}

# --------------------------------------------------------------------------
# CSS partagé (sobre, responsive, clair + sombre, sans dépendance externe)
# --------------------------------------------------------------------------
CSS = """
.card {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
    "Helvetica Neue", Arial, "Noto Sans", sans-serif;
  font-size: 17px;
  line-height: 1.55;
  text-align: left;
}

.prompt { font-size: 19px; font-weight: 600; margin: 0 0 4px 0; }

.answer > div { margin: 0 0 12px 0; }
.answer > div:last-child { margin-bottom: 0; }

/* Blocs conceptuels : bordure d'accent + fond gris translucide.
   Le fond gris neutre reste visible sur fond clair comme sur fond sombre. */
.definition, .distinction, .thesis, .argument, .objection,
.example, .reference, .citation, .note {
  border-left: 4px solid rgba(127, 127, 127, 0.55);
  background: rgba(127, 127, 127, 0.12);
  padding: 8px 12px;
  border-radius: 4px;
  margin: 0 0 12px 0;
}

.definition  { border-left-color: #2f80ed; }
.distinction { border-left-color: #2a9d8f; }
.thesis      { border-left-color: #1f9d70; }
.argument    { border-left-color: #c98a00; }
.objection   { border-left-color: #cc4b4b; }
.example     { border-left-color: #7d5cd6; }
.citation    { border-left-color: #7a6a55; }
.reference   { border-left-color: rgba(127, 127, 127, 0.55);
               background: rgba(127, 127, 127, 0.08); }
.note        { border-left-color: #4b7f9d; }

/* Libellé de bloc : explicite (accessibilité : jamais la couleur seule). */
.definition > strong, .distinction > strong, .thesis > strong,
.argument > strong, .objection > strong, .example > strong,
.reference > strong, .note > strong {
  display: block;
  font-size: 12px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  opacity: 0.75;
  margin: 0 0 2px 0;
}

blockquote.quote {
  margin: 0;
  padding: 10px 14px;
  border-left: 4px solid rgba(127, 127, 127, 0.55);
  background: rgba(127, 127, 127, 0.10);
  border-radius: 4px;
  font-style: italic;
  font-size: 18px;
}

p { margin: 0.35em 0; }
ul, ol { margin: 0.35em 0 0.35em 1.2em; padding: 0; }
li { margin: 0.15em 0; }

table { border-collapse: collapse; width: 100%; margin: 0.5em 0; }
th, td {
  border: 1px solid rgba(127, 127, 127, 0.35);
  padding: 5px 8px;
  text-align: left;
  vertical-align: top;
}
th { background: rgba(127, 127, 127, 0.12); }

hr { border: none; border-top: 1px solid rgba(127, 127, 127, 0.35); margin: 12px 0; }

code, .term {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: 0.95em;
}

/* Adaptations explicites au mode sombre (fond légèrement plus marqué). */
.nightMode .definition, .night_mode .definition,
.nightMode .distinction, .night_mode .distinction,
.nightMode .thesis, .night_mode .thesis,
.nightMode .argument, .night_mode .argument,
.nightMode .objection, .night_mode .objection,
.nightMode .example, .night_mode .example,
.nightMode .citation, .night_mode .citation,
.nightMode .note, .night_mode .note,
.nightMode blockquote.quote, .night_mode blockquote.quote {
  background: rgba(160, 160, 160, 0.16);
}
.nightMode .reference, .night_mode .reference {
  background: rgba(160, 160, 160, 0.10);
}

@media (prefers-color-scheme: dark) {
  .definition, .distinction, .thesis, .argument, .objection,
  .example, .citation, .note, blockquote.quote {
    background: rgba(160, 160, 160, 0.16);
  }
  .reference { background: rgba(160, 160, 160, 0.10); }
}
""".strip()


# --------------------------------------------------------------------------
# Fabriques de modèles
# --------------------------------------------------------------------------
def _model(name: str, fields: list[str], qfmt: str, afmt: str) -> genanki.Model:
    return genanki.Model(
        MODEL_IDS[name],
        name,
        fields=[{"name": f} for f in fields],
        templates=[{"name": name, "qfmt": qfmt, "afmt": afmt}],
        css=CSS,
    )


def build_models() -> dict[str, genanki.Model]:
    """Construit et retourne les modèles génériques de la base."""

    basic = _model(
        "Basic",
        ["Question", "Réponse", "Référence"],
        "<div class='prompt'>{{Question}}</div>",
        "{{FrontSide}}<hr id='answer'>"
        "<div class='answer'>{{Réponse}}</div>"
        "{{#Référence}}<div class='reference'><strong>Référence</strong>"
        "<div>{{Référence}}</div></div>{{/Référence}}",
    )

    concept = _model(
        "Concept",
        ["Concept", "Définition", "Distinction", "Explication", "Exemple", "Référence"],
        "<div class='prompt'>{{Concept}}</div>",
        "{{FrontSide}}<hr id='answer'><div class='answer'>"
        "{{#Définition}}<div class='definition'><strong>Définition</strong>"
        "<div>{{Définition}}</div></div>{{/Définition}}"
        "{{#Distinction}}<div class='distinction'><strong>Distinction</strong>"
        "<div>{{Distinction}}</div></div>{{/Distinction}}"
        "{{#Explication}}<div class='thesis'><strong>Explication</strong>"
        "<div>{{Explication}}</div></div>{{/Explication}}"
        "{{#Exemple}}<div class='example'><strong>Exemple</strong>"
        "<div>{{Exemple}}</div></div>{{/Exemple}}"
        "{{#Référence}}<div class='reference'><strong>Référence</strong>"
        "<div>{{Référence}}</div></div>{{/Référence}}"
        "</div>",
    )

    citation = _model(
        "Citation",
        ["Citation", "Auteur", "Œuvre", "Référence", "Explication"],
        "<div class='citation'><blockquote class='quote'>{{Citation}}</blockquote></div>",
        "{{FrontSide}}<hr id='answer'><div class='answer'>"
        "<div class='reference'><strong>Auteur</strong><div>{{Auteur}}</div></div>"
        "<div class='reference'><strong>Œuvre</strong><div>{{Œuvre}}</div></div>"
        "{{#Référence}}<div class='reference'><strong>Référence</strong>"
        "<div>{{Référence}}</div></div>{{/Référence}}"
        "{{#Explication}}<div class='thesis'><strong>Explication</strong>"
        "<div>{{Explication}}</div></div>{{/Explication}}"
        "</div>",
    )

    auteur = _model(
        "Auteur",
        ["Question", "Réponse", "Référence"],
        "<div class='prompt'>{{Question}}</div>",
        "{{FrontSide}}<hr id='answer'>"
        "<div class='answer'>{{Réponse}}</div>"
        "{{#Référence}}<div class='reference'><strong>Référence</strong>"
        "<div>{{Référence}}</div></div>{{/Référence}}",
    )

    oeuvre = _model(
        "Oeuvre",
        ["Question", "Réponse", "Référence"],
        "<div class='prompt'>{{Question}}</div>",
        "{{FrontSide}}<hr id='answer'>"
        "<div class='answer'>{{Réponse}}</div>"
        "{{#Référence}}<div class='reference'><strong>Référence</strong>"
        "<div>{{Référence}}</div></div>{{/Référence}}",
    )

    return {
        "Basic": basic,
        "Concept": concept,
        "Citation": citation,
        "Auteur": auteur,
        "Oeuvre": oeuvre,
    }
