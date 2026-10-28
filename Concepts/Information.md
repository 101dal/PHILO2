---
type: concept
tags: [information, cybernétique, science, technique]
---

# Information

## 1. Définition

Le latin *informare* signifie donner forme, façonner, et par extension instruire, former l'esprit. Jusqu'au XIX<sup>e</sup> siècle, « information » désigne l'action d'informer quelqu'un, c'est-à-dire de lui transmettre une nouvelle qui modifie son état de connaissance. Le mot bascule au XX<sup>e</sup> siècle lorsqu'il devient un **objet technique mesurable** : en 1948, Claude Shannon publie « A Mathematical Theory of Communication » et donne à l'information une définition quantitative, indépendante du contenu.

La définition technique est celle-ci : **l'information est la mesure de la réduction d'incertitude produite par la réception d'un message.** Si une source peut émettre *n* messages également probables, l'information reçue en apprenant lequel a été émis vaut log₂ *n* ; l'unité est le **bit** (*binary digit*), terme proposé par John Tukey et adopté par Shannon. Pour une distribution de probabilités, la quantité d'information — notée *H* — est la somme des probabilités pondérées par leur logarithme négatif. Le message le plus informatif est le plus imprévisible ; un message certain n'apporte aucune information.

Trois traits doivent être retenus. L'information est **relationnelle** : elle n'est pas une propriété du message seul, mais du couple message / récepteur dont l'incertitude est réduite. Elle est **quantitative** : elle mesure une quantité, non une valeur de vérité. Elle est **indépendante du sens** : Shannon précise explicitement que les aspects sémantiques de la communication ne concernent pas le problème de l'ingénieur. C'est cette dernière clause qui fait tout le problème philosophique.

Car le mot courant ne se réduit pas à la mesure. On parle d'« information » pour un contenu (l'information que Paris est en France), pour un support (un fichier), pour une marchandise (l'industrie de l'information), pour un renseignement (les services de renseignement). Une théorie de l'information doit décider si ces usages sont des extensions analogiques du concept technique ou si le concept technique est une abstraction appauvrie d'une notion plus riche.

## 2. Contexte et problème

La théorie de Shannon naît d'un problème d'ingénierie : les compagnies téléphoniques veulent transmettre le plus de messages possible sur un câble, malgré le bruit. Shannon montre qu'on peut définir une **capacité** de canal, c'est-à-dire un débit maximal d'information fiable, et qu'on peut approcher cette capacité par un codage approprié. Le résultat est doublement remarquable : il est mathématiquement rigoureux et il est **substrat-indépendant** — le même théorème vaut pour un câble, une onde radio, un disque.

Le contexte immédiat est celui de la cybernétique naissante. Wiener travaille sur les mêmes problèmes au même moment ; sa *Cybernetics* paraît également en 1948, et les deux entreprises se recoupent sans se confondre. Shannon mesure ; Wiener généralise. L'un construit une théorie de la transmission, l'autre une théorie de la commande. Les conférences Macy (1946-1953) font circuler les concepts entre ingénieurs, neurophysiologistes et sciences sociales.

Le problème philosophique se noue en trois questions. **L'information est-elle une substance ou une relation ?** Si elle est une quantité physique, on peut l'extraire, la stocker, la transférer ; si elle est une relation, elle n'existe que pour un système capable de discriminer. **Le sens est-il réductible à la syntaxe ?** La théorie de Shannon fonctionne sans sémantique ; peut-on pour autant expliquer la compréhension par le seul traitement de symboles ? **L'information est-elle le principe du vivant ?** Depuis Schrödinger, on décrit l'organisme comme un système qui importe de l'ordre et exporte du désordre ; le « code génétique » semble faire de l'information le support de l'hérédité. Mais si tout est information, le concept perd sa prise et devient une métaphore universelle.

Un dernier enjeu, politique : l'information est devenue une ressource économique centrale, non rivale (sa consommation par l'un ne la retire pas à l'autre) et de coût marginal quasi nul. Cela en fait un objet de luttes : propriété intellectuelle, données personnelles, plateformes, surveillance.

## 3. Chez les auteurs

### 3.1 Shannon : la mesure et le refus du sens

**Formulation.** « A Mathematical Theory of Communication » (*Bell System Technical Journal*, 1948) définit une source d'information par une distribution de probabilités sur des symboles, et une mesure *H* de l'incertitude. Le bit est l'unité de cette mesure.

**Problème.** Comment transmettre un message de manière fiable sur un canal bruité, au plus près de la limite théorique ?

**Distinctions.** Shannon distingue la **source** (qui produit les messages), le **canal** (qui les transporte), le **codage** (qui les adapte au canal) et le **bruit** (qui les altère aléatoirement). Il distingue l'information proprement dite de la **redondance**, qui répète sans informer et permet de détecter ou corriger les erreurs. Il distingue enfin la quantité d'information et la **signification**, qu'il met hors jeu.

**Argument.** L'incertitude d'une source se mesure par le nombre de messages possibles et par leurs probabilités. Un message très probable apporte peu ; un message improbable apporte beaucoup. On peut donc quantifier l'information sans rien savoir de ce qu'elle dit, comme on pèse une lettre sans la lire. Le théorème du codage prouve qu'il existe des codes approchant la capacité du canal avec une probabilité d'erreur arbitrairement faible.

**Conséquence.** L'information devient une grandeur manipulable, comparable, optimisable. Mais la théorie n'est pas une théorie de la connaissance : elle ne dit rien de la vérité, de la référence ou de la compréhension. C'est une théorie de la **fiabilité** de la transmission, non de la **validité** du contenu.

**Objection.** Le refus du sens est méthodologiquement légitime mais philosophiquement coûteux : il laisse croire que tout ce qui compte dans un message est sa quantité. Et la mesure suppose une source probabilisée, donc un modèle statistique qui n'est jamais donné avec l'objet.

### 3.2 Wiener et Brillouin : information et entropie

**Formulation.** Wiener identifie l'information à une **entropie négative** : elle est ce qui s'oppose à la dégradation, ce qui maintient l'ordre d'un système. Brillouin, dans *Science and Information Theory* (1956), formalise la notion de **néguentropie** et l'applique au démon de Maxwell : pour acquérir de l'information, il faut dépenser de l'énergie.

**Problème.** Comment un système peut-il maintenir son ordre alors que la thermodynamique prévoit la croissance de l'entropie ?

**Distinctions.** Il faut distinguer l'**entropie thermodynamique** (une grandeur physique, mesurée en joules par kelvin) et l'**entropie de Shannon** (une incertitude sur une distribution de probabilités). Les deux ont la même forme mathématique, ce qui n'implique pas qu'elles soient identiques.

**Argument.** Un organisme, une machine, une société sont des îlots d'ordre dans un univers qui se désorganise. Ils ne violent pas le second principe : ils exportent leur entropie vers l'environnement. L'information est ce qui permet de sélectionner, parmi les configurations possibles, celle qui est viable — elle est donc un facteur d'ordre, mais un ordre payé.

**Conséquence.** Le rapprochement entre information et physique devient un programme de recherche : la thermodynamique du calcul (principe de Landauer : effacer un bit coûte au minimum *kT* ln 2) montre que le traitement de l'information a un coût matériel. L'information n'est pas un esprit pur flottant au-dessus de la matière.

**Objection.** L'assimilation de l'information à la néguentropie est suggestive mais glissante : elle confond une mesure d'incertitude avec une grandeur physique, et elle fait de l'ordre une valeur alors que l'ordre n'est pas nécessairement bon. Un cristal est ordonné, une société totalitaire aussi.

### 3.3 Schrödinger et la biologie : le code et la vie

**Formulation.** Dans *What Is Life?* (1944), Schrödinger décrit le chromosome comme un « cristal apériodique » porteur d'un « code-script », et l'organisme comme un système qui se nourrit d'entropie négative. Après la double hélice (1953), la biologie moléculaire adopte massivement le vocabulaire de l'information : code, transcription, traduction, message, programme.

**Problème.** Comment expliquer la transmission fidèle d'une structure complexe à travers des générations ?

**Distinctions.** On distingue l'**information génétique** (la séquence, considérée comme porteuse d'instructions) et l'**information épigénétique** (les marques qui modulent l'expression) ; le **génotype** et le **phénotype** ; le programme et son exécution.

**Argument.** La séquence d'ADN est une structure discrète, copiable, dont les variations produisent des variations phénotypiques héréditaires. On peut donc la traiter comme un texte : un alphabet de quatre lettres, des mots de trois lettres, une syntaxe de régulation. Le vivant devient un système de traitement d'information dont l'évolution est une modification du programme.

**Conséquence.** Le « paradigme informationnel » unifie biologie, informatique et sciences cognitives : l'hérédité, la perception, la mémoire sont décrites comme des transferts d'information. Il permet des manipulations inédites (séquençage, édition génomique) et transforme la biologie en technoscience.

**Objection.** La métaphore du programme importe une intentionnalité qui n'est pas dans la molécule : un génome n'est pas un texte écrit pour être lu, et personne ne l'a codé. Des critiques internes à la biologie — Evelyn Fox Keller, *The Century of the Gene* (2000), ou Henri Atlan sur l'auto-organisation — ont montré que la causalité génétique est distribuée, contextuelle, et que le « programme » est une figure de style devenue institution.

### 3.4 Ruyer : l'information ne se produit pas dans les machines

**Formulation.** *La Cybernétique et l'origine de l'information* (1954) conteste la prétention de la cybernétique à expliquer l'apparition de l'information. Une machine peut transmettre, stocker, transformer de l'information ; elle ne peut pas en **produire** au sens fort.

**Problème.** Si l'information est ce qui réduit l'incertitude, d'où vient la structure qui la porte ?

**Distinctions.** Ruyer distingue l'information **thématique** (le contenu d'un message, saisissable comme un tout) et l'information **machine** (la séquence d'états d'un dispositif). Il distingue le traitement, qui est local et aveugle, et la compréhension, qui suppose un **survol**, c'est-à-dire la saisie d'une forme comme unité.

**Argument.** Un message n'est un message que pour une conscience qui en embrasse la forme. La machine ne survole rien : elle exécute des opérations dont la cohérence d'ensemble n'est jamais présente pour elle. L'information présuppose donc une unité psychique ; elle n'est pas une grandeur physique autosuffisante.

**Conséquence.** La cybernétique et la théorie de l'information sont des sciences de la transmission, non de la création. Le vivant, qui produit sans cesse des formes nouvelles, ne peut être expliqué par un simple traitement d'information : il faut une source d'information, et cette source n'est pas mécanisable.

**Objection.** L'argument présuppose une définition de la conscience que les sciences cognitives récusent ; et les systèmes auto-organisateurs produisent effectivement de l'ordre nouveau sans superviseur. La notion de « survol » est plus une intuition métaphysique qu'un concept opératoire.

### 3.5 L'information comme bien : l'économie et la surveillance

**Formulation.** Avec l'informatique de réseau, l'information devient une ressource économique et un objet de pouvoir. Shoshana Zuboff, dans *In the Age of the Smart Machine* (1988) puis *The Age of Surveillance Capitalism* (2019), décrit la transformation de l'information en « surplus comportemental » exploité par les plateformes.

**Problème.** Que devient l'information quand elle n'est plus un message mais une donnée captée, agrégée et vendue ?

**Distinctions.** Il faut distinguer la **donnée** (l'enregistrement brut), l'**information** (la donnée interprétée dans un contexte) et la **connaissance** (l'information intégrée dans un jugement). La chaîne donnée-information-connaissance n'est pas automatique : elle exige des hypothèses et des normes.

**Argument.** L'information est non rivale et reproductible à coût quasi nul, ce qui devrait la rendre abondante ; mais sa valeur dépend de la rareté de l'attention et de la capacité de calcul. D'où une économie de l'enclosure : brevets, plateformes, données personnelles, modèles propriétaires.

**Conséquence.** La question de l'information cesse d'être seulement épistémologique : elle devient celle de la répartition du pouvoir de capter, de traiter et d'interpréter. Le « droit à l'information » et la protection des données sont des enjeux politiques, non des détails techniques.

**Objection.** Le concept de « surveillance capitalism » est large et parfois peu falsifiable ; et l'assimilation de toute captation de données à une expropriation méconnaît les services rendus. La critique normative doit être distinguée de la description économique.

## 4. Distinctions conceptuelles

- **Information / donnée / connaissance.** La donnée est un enregistrement ; l'information est une réduction d'incertitude ; la connaissance est une information justifiée et intégrée. La confusion des trois est l'erreur la plus commune du discours sur la « société de l'information ».
- **Information syntaxique / sémantique.** La première concerne la forme et la probabilité des signaux ; la seconde le contenu propositionnel et sa vérité. Shannon traite la première ; la philosophie du langage, la seconde.
- **Information / entropie.** Même forme mathématique, statuts différents : l'entropie de Shannon mesure une incertitude, l'entropie physique une dégradation de l'énergie.
- **Information / sens / signification.** Le sens est ce qu'un signe signifie pour un interprète ; la signification est la valeur conventionnelle d'un signe dans une langue. Un message peut avoir une information élevée et aucun sens.
- **Bit / symbole.** Le bit est une unité de mesure, le symbole une unité de signification. Un symbole peut valoir plusieurs bits ; un bit ne dit rien à lui seul.
- **Analogue / numérique.** L'analogique varie continûment, le numérique discrètement ; la numérisation est une traduction, donc une perte et une sélection.
- **Information / forme.** Au sens aristotélicien, la forme est ce qui fait qu'une chose est ce qu'elle est ; l'information technique est une mesure de probabilité. Le mot « information » hérite de cette ambiguïté.
- **Information génétique / information culturelle.** La première est inscrite dans des molécules et transmise par hérédité ; la seconde circule par apprentissage et institutions. Les traiter comme un même « flux d'information » est une métaphore à surveiller.

## 5. Œuvres et passages localisés

- Claude Shannon, « A Mathematical Theory of Communication », *Bell System Technical Journal*, vol. 27, 1948 : définition de *H*, capacité de canal, codage.
- [[Auteurs/Norbert Wiener|Wiener]], *Cybernetics* (1948), chapitres sur l'information et l'entropie ; *The Human Use of Human Beings* (1950).
- Léon Brillouin, *Science and Information Theory* (1956) : néguentropie, démon de Maxwell.
- Erwin Schrödinger, *What Is Life?* (1944) : cristal apériodique, code-script, entropie négative.
- [[Auteurs/Raymond Ruyer|Ruyer]], *La Cybernétique et l'origine de l'information* (1954).
- Gregory Bateson, *Steps to an Ecology of Mind* (1972) : l'information comme « différence qui fait une différence ».
- Evelyn Fox Keller, *The Century of the Gene* (2000) : critique du paradigme du programme génétique.
- [[Auteurs/Shoshana Zuboff|Zuboff]], *The Age of Surveillance Capitalism* (2019) ⚠️ : information, données et pouvoir.
- Rolf Landauer, « Irreversibility and Heat Generation in the Computing Process » (1961) : coût thermodynamique de l'effacement d'un bit.

## 6. Objections et controverses

1. **Le fossé sémantique.** Une théorie quantitative ne peut pas rendre compte du contenu. On peut mesurer combien d'information porte une phrase sans savoir si elle est vraie, pertinente ou même compréhensible. Vouloir déduire la sémantique de la syntaxe est le programme de l'IA symbolique, et l'un de ses échecs.
2. **La confusion des entropies.** Le rapprochement entre Shannon et Boltzmann est mathématiquement fondé sur une analogie de forme ; il ne fonde pas une identité de nature. Beaucoup de discours « informationnels » sur la physique ou la biologie reposent sur ce glissement.
3. **La métaphore du code.** Parler d'« information génétique » suppose un émetteur, un code, un récepteur ; dans la cellule, il n'y a qu'une chimie. La métaphore est féconde heuristiquement mais trompeuse ontologiquement.
4. **L'idéologie de la société de l'information.** L'idée que l'information remplacerait la matière et l'énergie sert à présenter le capitalisme numérique comme une économie immatérielle, alors qu'il repose sur des mines, des câbles, des centres de données et du travail.
5. **L'information n'est pas le savoir.** La surabondance d'informations peut diminuer le savoir en saturant l'attention et en brouillant les critères de fiabilité. La question de la hiérarchie des sources est irreductiblement normative.
6. **Le coût matériel.** Le bit n'est pas gratuit : il consomme de l'énergie, de l'eau, des terres rares. La « dématérialisation » est une illusion de perspective.
7. **Le politique.** La mesure de l'information suppose un modèle probabiliste, donc des choix : qu'est-ce qu'un événement possible, qu'est-ce qu'un signal pertinent ? Ces choix ne sont pas neutres, et ils sont souvent invisibles.

## 7. Réseau

[[Notions/Technique|Technique]] · [[Notions/Science|Science]] · [[Notions/Vérité|Vérité]] · [[Notions/Langage|Langage]] · [[Concepts/Cybernétique|Cybernétique]] · [[Concepts/Signe|Signe]] · [[Concepts/Signifiant et signifié|Signifiant et signifié]] · [[Concepts/Automatisation|Automatisation]] · [[Concepts/Rationalité|Rationalité]] · [[Concepts/Objectivité|Objectivité]] · [[Repères/Continu - Discontinu|Continu - Discontinu]] · [[Repères/Nature - Culture|Nature - Culture]]

[[Auteurs/Norbert Wiener|Norbert Wiener]] · [[Auteurs/Raymond Ruyer|Raymond Ruyer]] · [[Auteurs/Shoshana Zuboff|Shoshana Zuboff]] · [[Auteurs/Simondon|Simondon]] · [[Auteurs/Georges Canguilhem|Georges Canguilhem]] · [[Auteurs/Herbert Simon|Herbert Simon]]
