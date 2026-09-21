# AGENT.md — Mémoire opérationnelle du vault de philosophie

> **Objectif du projet** : transformer ce vault Obsidian en une encyclopédie philosophique personnelle niveau ENS Ulm (préparation concours), tout en garantissant une maîtrise parfaite du programme de Terminale.
> Niveau cible : Terminale maîtrisée → CPGE → universitaire avancé.

---

## 1. Architecture du vault (décision PASS 2)

```
Notions/          # 17 notions du programme (fiches-cartographies approfondies)
Auteurs/          # Une fiche par philosophe (fiches introductives approfondies)
Œuvres/           # Fiches d'œuvres philosophiques majeures (structure + problème + passages)
Concepts/         # Fiches de concepts transversaux (Cogito, Conatus, Autonomie…)
Exemples/         # Réservoir d'exemples littéraires, artistiques, cinématographiques
Repères/          # Distinctions du vocabulaire (dossier officiel)
Méthodologie/     # Dissertation, explication de texte, problématisation, oral
Problèmes/        # (optionnel) Grandes problématiques transversales
Travaux écrits/   # Production personnelle de l'élève — NE PAS MODIFIER
Chapitres/        # Cours + dissertations de l'élève — conserver comme corpus source
Fiches révision/  # Corpus source — à fusionner/absorber progressivement
```

- Les wikilinks sont le principal système de connexion. Les dossiers ne sont qu'un rangement.
- Double navigation exigée : verticale ([[Kant]] en profondeur) et horizontale ([[Liberté]] → Kant → Spinoza → Rousseau → Sartre).

## 2. Conventions

### Nommage de fichiers
- Fiches d'auteurs : `Auteurs/<Nom>.md` (nom usuel, ex. `Saint Augustin.md`, non `Augustinus.md`)
- Œuvres : `Œuvres/<Titre>.md` (titre français usuel, ex. `Critique de la raison pure.md`)
- Concepts : `Concepts/<Concept>.md`
- Exemples : `Exemples/<Objet>.md` (ex. `Les Temps modernes.md`)
- Repères : `Repères/<A - B>.md`

### Frontmatter (obligatoire)
```yaml
---
type: notion | auteur | oeuvre | concept | exemple | repere | methode | probleme
tags: [au plus 2-4 tags pertinents]
---
```

### Liens
- Wikilinks uniquement quand intellectuellement pertinents (pas de lien décoratif).
- Toute fiche d'auteur doit lier : notions traitées, œuvres (fiches si créées), concepts, auteurs en relation (influence/critique/opposition).
- Toute fiche de notion doit lier : auteurs, concepts, œuvres, exemples, notions voisines.

## 3. Règles de sourcing (NON NÉGOCIABLE)

1. **Ne jamais inventer** : citation, page, chapitre, proposition, date, attribution. Si incertain → marquer `⚠️ À vérifier` ou omettre.
2. Localiser les passages précis quand c'est vérifiable : `Éthique, III, scolie de la prop. 2` ; `République, VII, 514a-521b`.
3. Sources autorisées : textes primaires, PhiloLog (philolog.fr), Stanford Encyclopedia of Philosophy, IEP, Gallica, Persée, éditions numériques fiables, universités.
4. **Sources interdites** : Wikipédia comme source intellectuelle, sites de dissertations, blogs, contenu IA, agrégateurs.
5. Distinguer les niveaux de discours : ce que dit l'auteur / l'interprétation d'un commentateur / le fait historique / la conséquence philosophique / l'objection.
6. Les références s'intègrent au fil du texte (pas de bibliographie décorative systématique).
7. PhiloLog = corpus de recherche, jamais à recopier massivement.

## 4. Critères de qualité d'une fiche (checklist fiche centrale)

- [ ] Définition précise / problème philosophique / concepts / thèses / arguments / distinctions
- [ ] Œuvres + passages précis + citations vérifiées
- [ ] Objections + réponses
- [ ] Relations auteurs/notions (wikilinks)
- [ ] Exemples pertinents (éviter le rabâché : Joconde, Guernica)
- [ ] Aucune formulation vague (« Kant pense que la liberté est importante » = interdit)
- [ ] Priorité aux arguments (« Kant affirme X parce que… ») et aux distinctions

## 5. État d'avancement

### Audit initial (fait)
- **Notions/** : 17 fiches (~1200 mots chacune), couverture complète du programme 2020, niveau Terminale+. À approfondir vers niveau ENS.
- **Auteurs/ folder** : CRITIQUE — 9/11 fichiers vides (Kant, Spinoza, Hume, Nietzsche, Rousseau, Épicure, Épictète, Jankélévitch, Aristippe). Aristote (44 l.) et Descartes (96 l.) existent mais minces. Le vrai contenu est dans `Auteurs.md` (synthèse monolithique de 257 lignes, ~40 auteurs) à éclater en fiches individuelles puis à approfondir massivement.
- **Auteurs.md** : contenu correct mais format liste ; à conserver temporairement comme source, à éclater.
- **Exemples.md** : 749 lignes, bons exemples par notion (Magritte, Duchamp, Clouzot, Black Mirror, Banksy, Nick Ut…). À éclater en fiches `Exemples/` + enrichir de références moins attendues.
- **Définitions.md, Tout.md, Résumé.md** : synthèses de cours, cohérentes avec les notions.
- **Chapitres/** : 7 chapitres = dissertations travaillées (bonne matière pour problématiser).
- **Repères/** : 12 fichiers minimaux, DOUBLONS à fusionner : `Essence - Accidentel` + `Essentiel - accidentel` ; `Objectif - Subjectif` + `Subjectif - objectif`.
- **Méthodologie/** : typo → renommer `Méthodologie/`.
- **Absents** : Œuvres/, Concepts/, Exemples/ (dossiers), fiche Platon (mentionné partout, jamais fiché), Hegel, Marx, Sartre, Bergson, Freud, Pascal, Heidegger, Arendt, et tous les auteurs secondaires.

### Décisions architecturales prises
- Conserver la structure Notions/Auteurs/Repères, ajouter Œuvres/Concepts/Exemples.
- Ne pas supprimer Chapitres/ et Travaux écrits/ (production de l'élève, valeur problématique).
- `Auteurs.md`, `Exemples.md`, `Définitions.md`, `Tout.md`, `Résumé.md` : conservés en racine comme corpus source tant que l'éclatement n'est pas terminé.

## 6. Sources déjà exploitées

- (à compléter au fur et à mesure)

## 7. Travail restant / lacunes connues

Voir `TODO.md` — fichier de suivi mis à jour à chaque vague de travail.
