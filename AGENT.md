# AGENT.md — Mémoire opérationnelle du vault de philosophie

> **Objectif du projet** : transformer ce vault Obsidian en encyclopédie philosophique personnelle niveau **ENS Ulm (section philosophie)**, tout en garantissant la maîtrise parfaite du programme de **Terminale**.
> Niveau cible : Terminale maîtrisée → CPGE → universitaire avancé. Pas de plafond artificiel, mais profondeur **jamais gratuite**.
> **Toute fiche doit permettre de PENSER et de PARLER (oral ENS), pas seulement de réciter.**

---

## 1. Architecture du vault (décision PASS 2 — en vigueur)

```
Notions/          # 17 notions du programme + notions transversales (fiches-cartographies ENS)
Auteurs/          # 1 fiche par philosophe (introduction approfondie : contexte, thèses, arguments, œuvres, réseau)
Œuvres/           # 1 fiche par œuvre majeure (structure, problème, passages localisés, difficultés d'interprétation)
Concepts/         # Concepts transversaux (Cogito, Conatus, Autonomie, Hétéronomie, Catharsis…)
Exemples/         # Réservoir d'exemples littéraires/artistiques/cinématographiques/historiques
Repères/          # Distinctions du vocabulaire philosophique (liste officielle)
Méthodologie/     # Dissertation, explication de texte, problématisation, ORAL
Travaux écrits/   # Production personnelle de l'élève — NE PAS MODIFIER
Chapitres/        # Cours + dissertations de l'élève — corpus source, ne pas détruire
Fiches révision/  # Corpus source — à absorber progressivement
Auteurs.md Exemples.md Définitions.md Tout.md Résumé.md  # corpus source monolithique, à éclater
```

- **Wikilinks = principal système de connexion.** Les dossiers ne sont qu'un rangement.
- Double navigation exigée : **verticale** ([[Auteurs/Kant|Kant]] en profondeur) et **horizontale** ([[Notions/Liberté|Liberté]] → Kant → Spinoza → Rousseau → Sartre).
- Un lien n'est créé que s'il est **intellectuellement pertinent** (pas de lien décoratif parce qu'un mot apparaît).

## 2. Conventions (RESPECTER À LA LETTRE)

### Nommage de fichiers
- Auteurs : `Auteurs/<Nom usuel>.md` (ex. `Saint Augustin.md`, `Hannah Arendt.md`, `Épictète.md` — avec accents).
- Œuvres : `Œuvres/<Titre français usuel>.md` (ex. `Critique de la raison pure.md`, `Généalogie de la morale.md`).
- Concepts : `Concepts/<Concept>.md` (majuscule initiale).
- Exemples : `Exemples/<Titre (Auteur)>.md` (ex. `Blow-Up (Antonioni).md`).
- Repères : `Repères/<A> - <B>.md` (ex. `Essence - Accidentel.md`).
- Notions : `Notions/<Notion>.md`.

### Frontmatter (obligatoire, 2-4 tags max)
```yaml
---
type: notion | auteur | oeuvre | concept | exemple | repere | methode | probleme
tags: [tag1, tag2]
---
```

### Liens
- **Toujours** utiliser la forme `[[Dossier/Fichier|Texte affiché]]` pour les liens internes (ex. `[[Auteurs/Kant|Kant]]`, `[[Notions/Liberté|Liberté]]`, `[[Concepts/Cogito|Cogito]]`).
- Toute fiche d'auteur lie : notions, œuvres (fiches si créées), concepts, auteurs en relation (influence/critique/opposition/reprise).
- Toute fiche de notion lie : auteurs, concepts, œuvres, exemples, notions voisines.

### Structure-type d'une fiche AUTEUR (format en vigueur)
`# Nom (dates)` puis sections numérotées : **1. Situation** (contexte, influences, adversaires) · **2..n. Thèses** (formulation → problème → raisonnement → concepts → conséquence → objection → réponse) · **Œuvres et postérité** · **Réseau** (Notions / Auteurs / Concepts à créer).
Cible : 2000-4500 mots pour un grand auteur. Marquer `⚠️ À vérifier` tout point incertain.

### Structure-type d'une fiche CONCEPT (7 sections en vigueur)
`# Concept` · **Définition précise** · **Chez quel(s) auteur(s) : contexte et arguments** · **Distinctions** · **Œuvres et passages** · **Objections / controverses** · **Réseau**.
Cible : 1000-1500 mots.

### Structure-type d'une fiche ŒUVRE
Contexte · objectif · structure (parties/chapitres) · problème central · thèses · arguments · passages importants localisés · difficultés d'interprétation · liens (autres œuvres de l'auteur, autres philosophes, notions).
Cible : 2000-3000 mots pour une œuvre majeure.

### Structure-type d'une fiche EXEMPLE
`# Titre (Auteur, date)` · **L'œuvre** (contexte minimal) · **Le passage/scène précis** · **Le problème philosophique qu'il permet de penser** (expliquer COMMENT, pas seulement « ça parle de liberté ») · **Notions et concepts concernés** (wikilinks).
Cible : 900-1300 mots. Éviter le rabâché (Joconde, Guernica, caverne générique).

### Structure-type d'une fiche NOTION
Ancien format scolaire (`## <center>Notion N : …</center>` + Définitions/Distinctions · Problématiques · Thèses et Auteurs · Repères) **ou** format ENS (Définition/étymologie · Problématiques · Thèses approfondies · distinctions · passages · objections · réseau). Pour les nouvelles fiches ENS, viser 2500-3500 mots.

### Structure-type d'une fiche REPÈRE
Définitions des deux termes · pertinence de l'opposition · pièges · exemples localisés · wikilinks · frontmatter. Cible : 200-600 mots.

## 3. Règles de sourcing (NON NÉGOCIABLE)

1. **Ne jamais inventer** : citation, page, chapitre, proposition, date, attribution, traduction. Si incertain → `⚠️ À vérifier` ou omettre.
2. Localiser les passages précis quand c'est vérifiable : `Éthique, III, scolie de la prop. 2` ; `République, VII, 514a-521b` ; `Kant, Fondements, 4:421` (Akademie-Ausgabe).
3. Sources autorisées : textes primaires, **PhiloLog (philolog.fr)**, Stanford Encyclopedia of Philosophy (SEP), IEP, Gallica, Persée, éditions numériques fiables, sites universitaires, publications académiques.
4. **Sources interdites** : Wikipédia comme source intellectuelle, sites de dissertations, blogs, contenu IA, agrégateurs sans références.
5. Distinguer les **niveaux de discours** : ce que dit l'auteur / l'interprétation d'un commentateur (nommée) / le fait historique / la conséquence philosophique / l'objection / la synthèse.
6. Les références s'intègrent **au fil du texte** (pas de bibliographie décorative systématique).
7. **PhiloLog = corpus de recherche, jamais à recopier.** Comprendre → sélectionner → synthétiser → structurer → approfondir → relier → référencer.

## 4. Checklist d'une fiche centrale (avant de la dire terminée)

- [ ] Définition précise · problème philosophique · concepts · thèses · arguments · distinctions
- [ ] Œuvres + passages précis + citations vérifiées
- [ ] Objections + réponses
- [ ] Relations auteurs/notions (wikilinks pertinents)
- [ ] Exemples pertinents (non rabâchés)
- [ ] Aucune formulation vague (« Kant pense que la liberté est importante » = INTERDIT)
- [ ] Priorité aux arguments (« Kant affirme X parce que… ») et aux distinctions
- [ ] Niveau suffisant pour un oral exigeant

## 5. État d'avancement (mis à jour en continu)

### Volumétrie (≈ au 2026-10-04, après session « État/Justice »)
- Notions : 17 fiches (~66 000 mots) — 17/17 approfondies ENS ; **Art refondue en session 2026-09-22 (~7 000 mots)** ; **Justice refondue intégralement et État enrichi en session 2026-10-04** (voir « Session État/Justice »).
- Auteurs : 94 fiches (~231 000 mots) — session Art : +15 ; **session État/Justice : +19** (Benjamin Constant, Louis Althusser, Michael Walzer, Michael Sandel, Ronald Dworkin, Herbert Hart, Saint Thomas d'Aquin, Henry David Thoreau, Max Stirner, Pierre Kropotkine, Amartya Sen, Alasdair MacIntyre, Martin Luther King, Gandhi, Isaiah Berlin, Claude Lévi-Strauss, Charles Taylor + Rawls/Kelsen/Nozick préexistants enrichis). Encore : Horkheimer, Kojève, Searle, Kuhn, Feyerabend, Anscombe, Peirce, James, Fichte, Schelling, Hölderlin, Weil, Saussure, Plotin, Malebranche, Vico, Maine de Biran, Dilthey, Simmel, Cassirer, Cavaillès, Patočka, Leroi-Gourhan, Marcuse, Anders, Bayle, Cournot, Mannheim, Lacan, Nussbaum…
- Œuvres : 23 fiches (~50 000 mots) — session Art : +5 ; **session État/Justice : +3** (Théorie de la justice, Anarchie État et utopie, La Société contre l'État).
- Concepts : 41 fiches (~53 000 mots) — session Art : +8 ; **session État/Justice : +6** (Droit naturel, Égalité, Désobéissance civile, Bien commun, Contrat social, Mérite, Idéologie, Intérêt général — soit +8 en réalité).
- Exemples : 32 fiches (~35 000 mots) — session Art : +7 ; **session État/Justice : +5** (Antigone (Sophocle), Michael Kohlhaas (Kleist), 12 Hommes en colère (Lumet), Le Marchand de Venise (Shakespeare), The Ox-Bow Incident (Wellman)).
- Repères : 32 fiches (~18 000 mots) — session Art : +6 ; **session État/Justice : +4** (Droit naturel - Droit positif, Public - Privé, Universel - Particulier, Individu - Communauté).
- Méthodologie : 4 fiches — **vérifier la présence effective de « L'oral de philosophie »**.

### Décisions architecturales
- Conserver Notions/Auteurs/Repères ; dossiers Œuvres/Concepts/Exemples créés.
- Ne pas supprimer Chapitres/ ni Travaux écrits/ (production de l'élève).
- Corpus monolithiques racine conservés tant que l'éclatement n'est pas fini.

### Infrastructure corrigée
- Dossier renommé `Méthodologie/` (accent).
- Fichiers renommés `Auteurs/Épictète.md`, `Auteurs/Épicure.md` (accents) ; liens harmonisés.
- Liens `[[Arendt]]`/`[[Hannah Arendt]]` → `[[Auteurs/Hannah Arendt|Arendt]]`.
- **Session État/Justice** : liens réparés dans les fiches mission-scope (`[[Auteurs/MacIntyre|…]]`→`Alasdair MacIntyre`, `Lévi-Strauss`→`Claude Lévi-Strauss`, `Althusser`→`Louis Althusser`, `Jacques Ellul`→`Ellul`, `Aristippe`→`Aristippe de Cyrène`, `Constant`→`Benjamin Constant`). Le fichier notion réel est `Notions/Etat.md` **sans accent** (liens écrits `[[Notions/Etat|État]]`).

### Session « État/Justice » — approfondissement ENS (2026-10-04)
- **Couple conceptuel traité ensemble** (choix utilisateur) : `Notions/Justice.md` **refondue intégralement** (5498 mots, format ENS 13 sections, 21 conceptions 5.1-5.21 de Platon à Sen/féminisme, pont Justice-État §6) ; `Notions/Etat.md` **enrichie sans destruction** (9417 mots, conceptions 5.1-5.29 ; ajouts Bentham, Constant, Tocqueville, Mill, Nietzsche, Durkheim, Bourdieu, Habermas, Althusser, Popper + §5.29 pont « la justice comme fin, l'État comme institution du droit »).
- **19 auteurs créés**, **8 concepts**, **3 œuvres**, **5 exemples**, **4 repères** (détail en TODO.md § Session État/Justice).
- **4 vagues de sous-agents** (13+11+14+… tâches `deep`) + **5 agents de relecture critique adversariale** (fiches Justice/État, auteurs, concepts/œuvres/repères, exemples, audit global des liens).
- **Corrections appliquées après relecture** : Kohlhaas (publication Phöbus 1808 / Erzählungen 1810) ; 12 Hommes en colère (âge accusé 18 ans ; pièce de Sergel 1955 antérieure au film) ; Antigone (date 441-442 ; bornes de vers rendues dépendantes de l'édition Mazon/Jebb) ; Thoreau (*poll tax*, juillet 1846) ; Napoléon/Idéologie (1812-1813) ; liens cassés réparables ; annotations périmées ; cosmétique Etat.md (théorie des titres, V, 473c-d).
- **⚠️ résiduels transmis** : localisations à confirmer (Critique n° 16/n° 270 de Clastres ; *demoktesis* vs « démoktésie » ; pagination Nozick de la trad. française ; rôle de Kelsen à Nuremberg ; plusieurs ⚠️ de commentaires).

## 6. Sources déjà exploitées
- **PhiloLog** (philolog.fr) : source principale de construction pédagogique (notions, auteurs, textes) ; pour l'art : chapitre IX « L'art » + corpus dispersé (Kant, Hegel, Bergson, Freud, Castoriadis, Diderot, Balzac, Rilke, Valéry, Fumaroli).
- SEP / IEP : vérification localisations (Hegel PhG §§, Spinoza, Pascal, Rawls, etc. ; **Kant CJF AA 5:xxx, Hegel Werke 13, Benjamin, Danto/Goodman/Dickie/Genette, Rancière, non-occidental** en session Art).
- Textes primaires numériques (Wikisource, Gutenberg, Gallica, Perseus, penseesdepascal.fr).
- Détail des vérifications passées : voir `TODO.md` § « Vérifications pendantes » et § « Session Art » (⚠️ résiduels).

## 7. Méthode de travail (orchestration)
- **Parallélisation agressive** : vagues de sous-agents (jusqu'à ~15 simultanés), unités de travail **petites et vérifiables**.
- Chaque sous-agent lit `AGENT.md` avant d'écrire, respecte frontmatter/liens/sourcing, marque les incertitudes `⚠️`.
- Après chaque vague : vérification du réseau de liens, relecture critique, mise à jour de `TODO.md` et de cette section.
- Historique des grandes étapes → `TODO.md` § « Journal des vagues ».

## 8. Travail restant / lacunes connues
Voir `TODO.md` (suivi détaillé) — mis à jour à chaque vague.
