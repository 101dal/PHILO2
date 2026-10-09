# Base Anki de philosophie

Base de connaissances philosophique au format Anki, **reconstructible** depuis des
données sources versionnées dans le dépôt. Le fichier `.apkg` est un **artefact
généré** : la source de vérité est le dossier `data/`.

```
anki/
├── philosophie.apkg          ← base Anki finale (générée, importable)
├── build_philosophie.py      ← point d'entrée du générateur
├── philo_build/              ← code du générateur (modulaire)
│   ├── models.py             ← modèles de notes + CSS (clair/sombre)
│   ├── loader.py             ← chargement des données JSON
│   ├── validation.py         ← validation avant génération
│   └── builder.py            ← decks, notes, médias, export .apkg
├── data/                     ← SOURCE DE VÉRITÉ
│   ├── auteurs/              ← fiches d'auteurs (ex. kant.json)
│   ├── notions/              ← fiches de notions (ex. art.json)
│   ├── oeuvres/              ← fiches d'œuvres
│   ├── concepts/             ← concepts transversaux
│   ├── citations/            ← (réservé)
│   ├── courants/             ← (réservé)
│   ├── arguments/            ← (réservé)
│   ├── problematiques/       ← (réservé)
│   └── methodologie/         ← (réservé)
├── media/                    ← médias éventuels (référencés explicitement)
└── README.md
```

## Génération

Dépendance : `genanki` (testé avec 0.13.1).

```bash
pip install genanki
python anki/build_philosophie.py          # valide puis écrit anki/philosophie.apkg
python anki/build_philosophie.py --check  # validation seule, n'écrit rien
python anki/build_philosophie.py --quiet  # n'affiche que les erreurs
```

Le script :

1. charge les données (`data/**/*.json`) ;
2. valide (identifiants, champs obligatoires, deck, tags, HTML, doublons) ;
3. normalise ;
4. construit les modèles ;
5. construit les decks (identifiants **déterministes**) ;
6. construit les notes (GUID **stable** = identifiant de la note) ;
7. gère les médias ;
8. exporte `anki/philosophie.apkg` ;
9. affiche un rapport (notes, decks, modèles, avertissements, erreurs).

La génération est **annulée** en présence d'une erreur bloquante.

## Format des données

Un fichier JSON = un lot de notes, avec des valeurs par défaut.

```json
{
  "defaults": {
    "model": "Basic",
    "deck": "Philosophie::Notion::Art",
    "tags": ["philosophie", "notion", "notion_art"]
  },
  "notes": [
    {
      "id": "art-definition-etymologie",
      "model": "Concept",
      "deck": "Philosophie::Notion::Art::Définitions",
      "tags": ["definition"],
      "fields": {
        "Concept": "Art : étymologie et sens originel",
        "Définition": "<p>…</p>",
        "Référence": "<p>Aristote, <em>Éthique à Nicomaque</em>, VI, 3-7.</p>"
      }
    }
  ]
}
```

- `id` : **obligatoire**, stable, unique, en minuscules ASCII (`[a-z0-9_-]`).
- `model` : `Basic`, `Concept`, `Citation`, `Auteur` ou `Oeuvre`.
- `deck` : doit commencer par `Philosophie`.
- `tags` : normalisés (`^[a-z0-9]+(_[a-z0-9]+)*$`), sans accent ni majuscule.
- `fields` : HTML simple autorisé (`<p><strong><em><ul><ol><li><table><blockquote>…`).

## Identifiants stables

Chaque note porte un identifiant (`id`) utilisé comme **GUID Anki**. Conséquences :

- modifier une carte **met à jour** la note existante à l'import, sans créer de doublon ;
- changer le deck, les tags ou la formulation **conserve l'identité** de la carte ;
- reconstruire le `.apkg` ne produit **jamais** de doublons.

Ne **jamais** changer l'`id` d'une note existante : le faire crée une nouvelle note
(et laisse l'ancienne orpheline). Les identifiants de **modèles** et de **decks**
sont eux aussi fixes/déterministes.

## Convention des tags

Hiérarchie non hiérarchique (underscores) :

```
philosophie
auteur · auteur_kant · auteur_nietzsche
notion · notion_art · notion_liberte · notion_devoir
oeuvre · oeuvre_critique_de_la_faculte_de_juger
concept · concept_autonomie · concept_sublime · concept_beau · concept_genie
courant · courant_rationalisme
citation · argument · objection · comparaison · distinction · definition
exemple · problematique
```

Les **decks** servent la navigation ; les **tags** servent les relations
transversales (une carte d’esthétique vit dans `Concept::Sublime` mais porte
`notion_art` et `auteur_kant`).

## Hiérarchie des decks

Décks créés par cette base (les parents `Philosophie::…` sont générés par Anki) :

```
Philosophie::Notion::Art::{Définitions, Auteurs, Arguments, Œuvres, Problématiques, Exemples}
Philosophie::Auteur::Kant::{Concepts, Œuvres, Arguments, Citations, Comparaisons}
Philosophie::Concept::{Beau, Sublime, Goût, Génie, Esthétique, Autonomie, Hétéronomie, Impératif catégorique}
Philosophie::Œuvre::Critique de la faculté de juger::{Structure, Concepts, Arguments}
Philosophie::Œuvre::Critique de la raison pure::{Structure, Concepts, Arguments}
Philosophie::Œuvre::Critique de la raison pratique::{Structure, Concepts}
```

## Modèles de notes

| Modèle | Champs |
|---|---|
| Basic | Question · Réponse · Référence |
| Concept | Concept · Définition · Distinction · Explication · Exemple · Référence |
| Citation | Citation · Auteur · Œuvre · Référence · Explication |
| Auteur | Question · Réponse · Référence |
| Oeuvre | Question · Réponse · Référence |

Le CSS est **centralisé** dans `philo_build/models.py` et embarqué dans chaque modèle.
Il est conçu pour être **lisible en mode clair comme en mode sombre** : la couleur du
texte est **héritée du thème Anki** (toujours contrastée) ; les blocs conceptuels se
distinguent par un **libellé explicite** (accessibilité : jamais la couleur seule),
une bordure d’accent et un fond gris translucide valable sur fond clair et sombre.
Des surcharges `.nightMode` / `.night_mode` et `@media (prefers-color-scheme: dark)`
sont prévues.

## Médias

Placer les fichiers dans `anki/media/`. Un média n'est empaqueté que s'il est
**référencé** dans un champ (`<img src='…'>` ou `[sound:…]`) ; un média référencé
mais absent **bloque** la génération (jamais de référence cassée).

## Règles de contenu

- **Aucune citation, page ou attribution inventée** : toute citation est vérifiée
  (texte primaire / source universitaire) ou signalée `⚠️`.
- Les points incertains sont marqués `⚠️` (à vérifier) plutôt que présentés comme certains.
- Cartes **atomiques**, autonomes, testant une seule connaissance.
- Chaque carte pertinente porte une **référence** précise.
- Avant d'ajouter une carte, vérifier qu'elle n'existe pas déjà (déduplication).

## Workflow de mise à jour

```
LIRE L'EXISTANT → AUDITER → VÉRIFIER → AJOUTER/CORRIGER → DÉDUPLIQUER
→ REBUILD (python anki/build_philosophie.py) → philosophie.apkg
```
