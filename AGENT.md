# AGENT.md — Mémoire opérationnelle du vault de philosophie

> **Objectif du projet** : transformer ce vault Obsidian en encyclopédie philosophique personnelle niveau **ENS Ulm (section philosophie)**, tout en garantissant la maîtrise parfaite du programme de **Terminale**.
> Niveau cible : Terminale maîtrisée → CPGE → universitaire avancé. Pas de plafond artificiel, mais profondeur **jamais gratuite**.
> **Toute fiche doit permettre de PENSER et de PARLER (oral ENS), pas seulement de réciter.**
> **Principe opérationnel : profondeur utile et exactitude, avec un flux de travail direct et peu de contrôles redondants.**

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
Minimum indicatif : **2 000 mots** pour un grand auteur ; **aucun maximum** (une fiche peut dépasser 4 000 mots si le contenu le justifie). Ne pas allonger une fiche déjà solide pour atteindre une cible ; marquer `⚠️ À vérifier` tout point réellement incertain.

### Structure-type d'une fiche CONCEPT (7 sections en vigueur)
`# Concept` · **Définition précise** · **Chez quel(s) auteur(s) : contexte et arguments** · **Distinctions** · **Œuvres et passages** · **Objections / controverses** · **Réseau**.
Minimum indicatif : **1 000 mots** ; **aucun maximum**. Privilégier une définition et des distinctions précises aux développements répétitifs.

### Structure-type d'une fiche ŒUVRE
Contexte · objectif · structure (parties/chapitres) · problème central · thèses · arguments · passages importants localisés · difficultés d'interprétation · liens (autres œuvres de l'auteur, autres philosophes, notions).
Minimum indicatif : **2 000 mots** pour une œuvre majeure ; **aucun maximum**. Développer les parties utiles au problème traité, pas chaque section mécaniquement.

### Structure-type d'une fiche EXEMPLE
`# Titre (Auteur, date)` · **L'œuvre** (contexte minimal) · **Le passage/scène précis** · **Le problème philosophique qu'il permet de penser** (expliquer COMMENT, pas seulement « ça parle de liberté ») · **Notions et concepts concernés** (wikilinks).
Minimum indicatif : **900 mots** ; **aucun maximum**. Éviter le rabâché (Joconde, Guernica, caverne générique) et aller droit à la fonction philosophique de l’exemple.

### Structure-type d'une fiche NOTION
Ancien format scolaire (`## <center>Notion N : …</center>` + Définitions/Distinctions · Problématiques · Thèses et Auteurs · Repères) **ou** format ENS (Définition/étymologie · Problématiques · Thèses approfondies · distinctions · passages · objections · réseau). Pour les nouvelles fiches ENS, **2 500 mots est un minimum indicatif** (pas de maximum) : la couverture des problèmes et la qualité des arguments priment sur la longueur, mais on ne coupe pas un développement utile pour tenir un format.

### Structure-type d'une fiche REPÈRE
Définitions des deux termes · pertinence de l'opposition · pièges · exemples localisés · wikilinks · frontmatter. Minimum indicatif : **200 mots** ; **aucun maximum**.

## 3. Règles de sourcing (NON NÉGOCIABLE)

1. **Ne jamais inventer** : citation, page, chapitre, proposition, date, attribution, traduction. Si incertain → `⚠️ À vérifier` ou omettre.
2. Localiser les passages précis quand la localisation est disponible et fiable : `Éthique, III, scolie de la prop. 2` ; `République, VII, 514a-521b` ; `Kant, Fondements, 4:421` (Akademie-Ausgabe). Ne pas dépenser du temps à rechercher une pagination exacte si elle n'est pas accessible : paraphraser ou marquer l'incertitude.
3. Sources autorisées : textes primaires, **PhiloLog (philolog.fr)**, Stanford Encyclopedia of Philosophy (SEP), IEP, Gallica, Persée, éditions numériques fiables, sites universitaires, publications académiques.
4. **Sources interdites comme autorités finales** : Wikipédia, sites de dissertations, blogs non académiques, contenu IA et agrégateurs sans références. Wikipédia peut seulement fournir une piste de recherche.
5. Distinguer les **niveaux de discours** : ce que dit l'auteur / l'interprétation d'un commentateur (nommée si importante) / le fait historique / la conséquence philosophique / l'objection / la synthèse.
6. Les références s'intègrent **au fil du texte** ; pas de bibliographie décorative systématique.
7. **PhiloLog = corpus de recherche, jamais à recopier.** Comprendre → sélectionner → synthétiser → structurer → approfondir → relier → référencer.
8. **Vérification proportionnée au risque** : une source primaire ou académique de qualité suffit généralement pour une thèse classique. Recouper avec une seconde source surtout pour les citations exactes, les dates/attributions discutables, les traductions décisives et les interprétations controversées. Ne pas rechercher deux confirmations pour chaque affirmation.

## 4. Contrôle final intégré d'une fiche centrale

Faire **une seule passe finale**, en contrôlant les points suivants :

- [ ] Définition, problème philosophique, distinctions, thèses et arguments sont précis.
- [ ] Les références importantes sont traçables ; citations et localisations exactes sont contrôlées si elles sont présentées comme certaines.
- [ ] Les objections/réponses majeures, exemples utiles et liens pertinents sont présents.
- [ ] Aucune formulation vague ni confusion entre propos de l'auteur et commentaire.
- [ ] Frontmatter, nommage, wikilinks directs et structure de la fiche sont cohérents.
- [ ] Les incertitudes restantes sont visibles et reportées dans `TODO.md` si elles comptent.

**Ne pas lancer une seconde relecture générale par défaut.** Corriger durant cette passe, puis revérifier uniquement le point corrigé et ses conséquences directes. Une revue indépendante complémentaire est réservée à une controverse majeure, une fiche à fort risque factuel ou une modification structurelle étendue. Le contrôle doit être réel, mais proportionné : ne pas refaire une recherche déjà concluante sans signal d'erreur.

## 5. État d'avancement (mis à jour en continu)

### État du vault (dernier relevé détaillé : 2026-10-28, après Religion)
- Notions : 17 fiches (~180 600 mots), approfondies au format ENS ; **10 notions refondues** : Conscience, Devoir, Langage, Vérité, Science, Raison, Temps (2026-10-20 → 27), **Travail, Inconscient et Religion (2026-10-28)** ; Art refondue le 2026-09-22, Justice refondue et État enrichi le 2026-10-04.
- Auteurs : **220 fiches** (~683 900 mots). Derniers apports : 33 auteurs pour Travail, 20 pour Inconscient et 25 pour Religion (Anselme, Tertullien, Maître Eckhart, Malebranche, Voltaire, Bayle, Schleiermacher, Dostoïevski, Simmel, Lucien Lévy-Bruhl, Ernst Bloch, Rudolf Otto, Mircea Eliade, Marcel Mauss, Georges Dumézil, Martin Buber, Franz Rosenzweig, Karl Barth, Dietrich Bonhoeffer, Paul Tillich, Rudolf Bultmann, Georges Bataille, Albert Camus, Mary Douglas, Clifford Geertz). La liste détaillée et les auteurs restant à créer sont dans `TODO.md`.
- Œuvres : **78 fiches** (~269 800 mots) ; Concepts : **125** (~260 800 mots) ; Exemples : **58** (~81 300 mots) ; Repères : **61** (~47 200 mots) ; Méthodologie : 4 fiches (~3 900 mots), dont « L'oral de philosophie ».
- **Règle de longueur (décision utilisateur, 2026-10-28)** : les fourchettes de mots sont des **minimums**, pas des plafonds. Ne jamais écrire « 1000-1500 mots » comme une cible à ne pas dépasser.

### Décisions d'architecture et d'hygiène
- Conserver `Notions/`, `Auteurs/` et `Repères/` ; `Œuvres/`, `Concepts/` et `Exemples/` sont aussi en place.
- Ne pas supprimer `Chapitres/` ni `Travaux écrits/`. Les monolithes racine restent tant que leur migration n'est pas terminée.
- Le dossier est `Méthodologie/`. Les noms canoniques incluent `Auteurs/Épictète.md`, `Auteurs/Épicure.md` et `Auteurs/Hannah Arendt.md`. Le fichier de la notion État est `Notions/Etat.md` sans accent ; écrire le lien `[[Notions/Etat|État]]`.
- Les résiduels de la session État/Justice (localisations, traductions/termes discutés et questions d'interprétation) sont listés dans `TODO.md` ; ne pas les recontrôler globalement à chaque run.

## 6. Sources et travaux antérieurs

- Sources de recherche déjà exploitées : textes primaires fiables, PhiloLog, SEP/IEP, Gallica, Persée et éditions numériques. PhiloLog sert à orienter la recherche, jamais à recopier.
- Les vérifications et références propres aux sessions Art et État/Justice, ainsi que les réserves non résolues, sont suivies dans `TODO.md`. Reprendre ces informations si elles sont pertinentes ; ne pas refaire tout le travail documentaire par défaut.

## 7. Méthode de travail (orchestration)

- **Flux direct** : comprendre le besoin, examiner les fiches existantes, construire les contenus manquants, puis effectuer le contrôle final intégré. Pas de validations intermédiaires systématiques.
- **Paralléliser seulement si utile** : généralement 3 à 6 tâches indépendantes ; jusqu'à 8 si le sujet est particulièrement large. Aucun quota de sous-agents et aucune succession obligatoire de vagues.
- Unités possibles : auteurs/passages ; arguments/distinctions/objections ; histoire/controverses ; exemples/fiches connexes ; liens/cohérence. Éviter les lanes qui se chevauchent.
- Transmettre aux sous-agents les conventions pertinentes de `AGENT.md`. Éviter de leur faire refaire en parallèle la même recherche ou de relire systématiquement toute la base.
- Le responsable intègre, déduplique, résout les contradictions évidentes et vérifie en priorité les points sensibles. Après une correction, contrôler seulement ce qu'elle peut affecter.
- Mettre à jour `TODO.md` et cette section uniquement pour les changements durables, lacunes significatives et décisions utiles. Historique des grandes étapes → `TODO.md` § « Journal des vagues ».

### Règle d'efficacité

La profondeur reste élevée ; c'est la **redondance procédurale** qui doit diminuer. Ne pas multiplier les sources, passes, agents, commentaires ou fiches sans gain probable de fiabilité ou de compréhension. Les fourchettes de mots ci-dessus sont indicatives, pas des objectifs à atteindre. Ne jamais sacrifier une information importante au seul motif d'aller vite, mais ne jamais conserver une vérification qui n'apporte aucune assurance nouvelle.

## 8. Travail restant / lacunes connues
Voir `TODO.md` (suivi détaillé) — mis à jour à chaque vague.
