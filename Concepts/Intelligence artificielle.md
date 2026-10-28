---
type: concept
tags: [intelligence artificielle, technique, esprit, computation]
---

# Intelligence artificielle

## 1. Définition

L'expression « intelligence artificielle » désigne à la fois un **programme de recherche** — construire des machines capables de ce que nous appelons intelligence — et l'**ensemble des techniques** qui en résultent. Cette dualité explique la plupart des malentendus : on confond le projet (faire penser une machine), les moyens (des algorithmes) et les effets (des systèmes qui accomplissent des tâches cognitives).

La difficulté définitionnelle est intrinsèque. Une définition par la liste des tâches est instable : ce qui semblait hier intelligent (calculer, jouer aux échecs, reconnaître un visage) cesse de l'être dès qu'une machine le fait — phénomène souvent appelé « effet IA ». Une définition par l'essence (« penser », « comprendre ») est philosophiquement contestée, puisqu'elle présuppose résolue la question de la nature de la pensée. Une définition par la méthode (« simuler les processus cognitifs ») exclut les systèmes qui réussissent sans imiter la nature — c'est-à-dire la plupart des systèmes contemporains.

On peut donc définir l'IA comme **l'ensemble des dispositifs computationnels conçus pour produire des performances qui, chez un être humain, requièrent des capacités cognitives** : percevoir, raisonner, apprendre, décider, produire du langage, agir. Cette définition est volontairement anthropocentrée et comparative ; elle laisse ouverte la question de savoir si la machine *fait* la même chose que l'homme ou seulement *l'imite*.

Deux distinctions structurent le champ. La première oppose l'**IA faible** (ou étroite), qui excelle dans une tâche déterminée, et l'**IA forte** (ou générale), qui posséderait une intelligence comparable à la nôtre dans n'importe quel domaine. La seconde oppose l'**IA symbolique**, qui manipule des représentations explicites selon des règles, et le **connexionnisme**, qui ajuste les poids d'un réseau de neurones formels par apprentissage statistique.

## 2. Contexte et problème

L'IA se constitue dans l'après-guerre, au croisement de trois traditions. La **logique mathématique** fournit la notion de calcul formel et, avec Turing, celle de machine universelle : une seule machine peut simuler n'importe quelle autre machine à condition d'être programmée. La **cybernétique** fournit la boucle de rétroaction, le modèle du neurone formel (McCulloch et Pitts, 1943) et l'idée que le comportement intelligent peut être décrit sans référence à une intériorité. La **psychologie cognitive**, enfin, se donne l'esprit comme un système de traitement de l'information.

Le geste fondateur est celui de Turing, en 1950 : substituer à la question métaphysique « les machines peuvent-elles penser ? » un **test opérationnel**. Si une machine produit des réponses indiscernables de celles d'un humain dans une conversation, il n'y a plus de raison empirique de lui refuser l'intelligence. Le test déplace la question de l'essence vers la performance, et de l'introspection vers l'observation.

Le problème philosophique se distribue alors en trois questions. **Qu'est-ce que penser ?** Si penser est calculer, l'IA est possible en droit ; si penser suppose un rapport au monde, un corps, une histoire, une norme, alors la simulation ne suffit pas. **Le sens est-il réductible à la syntaxe ?** Un programme manipule des symboles selon leur forme, non selon leur signification : peut-il en sortir une sémantique ? **Qui est responsable ?** Quand une décision est prise par un système opaque, la responsabilité se disperse entre concepteurs, entraîneurs, utilisateurs et institutions.

À ces questions s'ajoute, depuis les années 2010, un problème politique : l'IA n'est plus seulement un laboratoire, elle est une infrastructure — recommandation, diagnostic, recrutement, crédit, police prédictive, génération de textes et d'images. La question « une machine peut-elle penser ? » se double de « que fait-elle à nos pratiques de vérité, de travail et de pouvoir ? ».

## 3. Chez les auteurs

### 3.1 Turing : le jeu de l'imitation

**Formulation.** « Computing Machinery and Intelligence » (*Mind*, vol. 59, n° 236, 1950) propose de remplacer la question « les machines peuvent-elles penser ? » par un jeu : un interrogateur dialogue à l'aveugle avec un humain et une machine ; si la machine réussit à se faire passer pour l'humain, on accordera qu'elle pense.

**Problème.** Comment décider de l'intelligence d'une machine sans critère métaphysique de la pensée ?

**Distinctions.** Turing distingue l'intelligence **opérationnelle** (la performance observable) de l'intelligence **introspective** (l'accès à ses propres états) ; il distingue la question de la **simulation** et celle de la **duplication** ; il distingue le calcul mécanique et la créativité apparente.

**Argument.** Turing examine et réfute neuf objections : l'objection théologique (penser est réservé à l'âme), l'objection de la tête dans le sable, l'objection mathématique tirée des théorèmes de Gödel, l'objection de la conscience, les objections de l'incapacité (être gentil, tomber amoureux, apprécier le vin), l'objection de Lady Lovelace (la machine n'invente rien), l'objection de la continuité du système nerveux, l'objection de l'informalité du comportement, l'objection des perceptions extrasensorielles. Sa réponse la plus profonde est celle de la **machine universelle** : puisqu'un calculateur numérique peut simuler n'importe quel processus discret, il n'y a pas de différence de principe entre les tâches.

**Conséquence.** Le test installe une conception **comportementaliste** de l'intelligence : est intelligent ce qui se comporte de manière indiscernable. Il rend la question empirique, mais il la rend aussi dépendante de la capacité de tromper.

**Objection.** Le test mesure la capacité à *imiter* un humain, non à *comprendre*. Un perroquet très bien dressé, ou un programme qui consulte une table de réponses, passerait le test sans penser. L'objection la plus célèbre est celle de la chambre chinoise.

### 3.2 Dartmouth et l'IA symbolique

**Formulation.** L'expression « artificial intelligence » est fixée à l'occasion de la conférence de Dartmouth, à l'été 1956, organisée notamment par John McCarthy, Marvin Minsky, Nathaniel Rochester et Claude Shannon. ⚠️ Les circonstances exactes, les participants et la paternité du terme demandent vérification ; la proposition de 1955 emploie déjà l'expression. Le programme est ambitieux : faire en sorte que chaque aspect de l'apprentissage et de l'intelligence puisse être décrit avec assez de précision pour qu'une machine le simule.

**Problème.** Peut-on représenter la connaissance sous forme de symboles et de règles explicites, et la manipuler mécaniquement ?

**Distinctions.** On distingue les **systèmes de production** (règles conditionnelles), les **réseaux sémantiques**, les **frames** et les **ontologies** ; et, sur le plan méthodologique, l'approche « top-down » (formaliser la connaissance) et l'approche « bottom-up » (apprendre à partir de données).

**Argument.** L'hypothèse du **système de symboles physiques** (Newell et Simon) énonce qu'un système de symboles physiques dispose des moyens nécessaires et suffisants pour l'action intelligente générale. Si la pensée est manipulation de représentations, alors un ordinateur bien programmé peut penser. Les succès des années 1960-1980 — démonstration de théorèmes, jeux, systèmes experts comme MYCIN en médecine — donnent crédit à cette hypothèse.

**Conséquence.** L'IA symbolique produit une vision de l'esprit comme **architecture fonctionnelle** : la cognition est un calcul sur des représentations, indépendant du support. Elle fournit aussi les premiers échecs retentissants : le problème du cadre, la fragilité des systèmes experts, l'explosion combinatoire, l'absence de sens commun. D'où les « hivers de l'IA ».

**Objection.** L'approche symbolique suppose que la connaissance puisse être explicitée en règles, alors que l'essentiel de notre compétence est tacite, incarnée, contextuelle. Elle formalise des domaines fermés et échoue dans le monde ouvert.

### 3.3 Le connexionnisme et l'apprentissage statistique

**Formulation.** Le connexionnisme modélise la cognition par des réseaux de unités simples connectées, dont les poids sont ajustés par apprentissage. Depuis le perceptron de Rosenblatt (1958) jusqu'aux réseaux profonds des années 2010, la filiation est continue malgré les interruptions.

**Problème.** Comment une machine peut-elle apprendre une régularité sans qu'on la lui dicte explicitement ?

**Distinctions.** On distingue l'apprentissage **supervisé** (à partir d'exemples étiquetés), **non supervisé** (découverte de structure) et par **renforcement** (par récompense) ; la **généralisation** (performance sur des cas nouveaux) et la **mémorisation** ; les représentations **distribuées** et les représentations **symboliques**.

**Argument.** Une fonction d'erreur, une descente de gradient et une architecture suffisamment riche permettent d'approximer des relations complexes entre entrées et sorties. La rétropropagation du gradient (popularisée au milieu des années 1980) rend l'apprentissage possible sur plusieurs couches ; la disponibilité de masses de données et de puissance de calcul, à partir des années 2010, fait le reste. Le résultat est spectaculaire sur la perception, la traduction, la génération de langage.

**Conséquence.** Le centre de gravité de l'IA se déplace de la **connaissance** vers la **corrélation** : on ne modélise plus le monde, on ajuste une fonction à des données. Cela produit des systèmes opaques, dont les performances sont remarquables et les raisons inaccessibles — d'où le problème de l'**explicabilité**.

**Objection.** Un réseau de neurones ne représente pas le monde, il ajuste une statistique ; il confond corrélation et causalité, et s'effondre hors de la distribution d'entraînement. La critique de Fodor et Pylyshyn (années 1980 ⚠️) ajoute que le connexionnisme ne rend pas compte de la **systématicité** de la pensée : si je comprends « le chat mange la souris », je comprends « la souris mange le chat ».

### 3.4 Searle : la chambre chinoise

**Formulation.** « Minds, Brains, and Programs » (*Behavioral and Brain Sciences*, 1980) propose une expérience de pensée : un homme enfermé dans une chambre reçoit des caractères chinois, suit des règles syntaxiques pour les manipuler et renvoie des caractères. De l'extérieur, il passe pour un locuteur du chinois ; de l'intérieur, il ne comprend rien.

**Problème.** Un programme qui manipule des symboles selon leur forme peut-il produire de la compréhension ?

**Distinctions.** Searle distingue l'**IA faible** (le programme est un outil pour étudier l'esprit) et l'**IA forte** (le programme *est* un esprit) ; la **simulation** et la **duplication** ; l'**intentionnalité intrinsèque** (celle des cerveaux) et l'**intentionnalité dérivée** (celle des symboles, qui vient de nous) ; la syntaxe et la sémantique.

**Argument.** Un programme est défini par des règles formelles, donc syntaxiques. Or la syntaxe ne suffit pas à produire la sémantique : les règles disent comment transformer des symboles, pas ce qu'ils signifient. Donc l'exécution d'un programme, si complexe soit-elle, ne produit pas de compréhension. La conclusion est que l'IA forte est fausse : la computation n'est pas constitutive de l'esprit, elle en est au mieux une simulation.

**Conséquence.** Searle réintroduit la **causalité biologique** au cœur du problème : seuls les cerveaux, avec leur chimie spécifique, produisent des états mentaux. Cela fonde le « naturalisme biologique » et une critique radicale de l'assimilation de l'esprit à un logiciel.

**Objection.** Les réponses classiques sont nombreuses : la **réponse du système** (ce n'est pas l'homme qui comprend, c'est le système entier) ; la **réponse du robot** (l'intentionnalité vient de l'interaction avec le monde) ; la **réponse du simulateur de cerveau** (si l'on simulait neurone par neurone, on aurait un esprit) ; la **réponse de la combinaison** ; la **réponse des autres esprits**. Searle les réfute par des distinctions parfois jugées ad hoc. Et l'expérience suppose une intuition (la compréhension supposerait un vécu subjectif) que les théoriciens de l'esprit computationnel récusent.

### 3.5 Block et l'objection du comportement

**Formulation.** Ned Block propose en 1981 l'expérience de « Blockhead » : un dispositif qui contiendrait une table de toutes les réponses possibles à toutes les questions possibles, et les restituerait par simple consultation, passerait le test de Turing sans aucune intelligence.

**Problème.** Le test mesure-t-il l'intelligence ou seulement l'indiscernabilité comportementale ?

**Distinctions.** Block distingue l'**intelligence** comme capacité causale interne et la **réponse** comme output ; il distingue le **fonctionnalisme** (l'esprit est défini par ses rôles causaux) et le **comportementalisme** (l'esprit est défini par ses outputs).

**Argument.** Si le test est purement comportemental, il est satisfait par un système dont l'immense table est préprogrammée, sans apprentissage ni compréhension. Or nous refuserions l'intelligence à Blockhead. Donc le test n'est pas un critère suffisant.

**Conséquence.** Le débat se déplace vers la question de l'**architecture** : ce n'est pas la performance qui compte, mais le processus qui la produit. Cela favorise les approches cognitivistes et, plus tard, incarnées.

**Objection.** L'argument repose sur une intuition (Blockhead n'est pas intelligent) qui peut être contestée ; et il suppose que l'intelligence est une propriété interne, ce que le behaviorisme récuse par principe.

## 4. Distinctions conceptuelles

- **IA faible / IA forte.** La première est un outil ; la seconde prétend être un esprit. Searle introduit la distinction pour rejeter la seconde tout en acceptant la première.
- **Intelligence / rationalité.** L'intelligence est une capacité de résolution ; la rationalité une norme de correction. Un système peut être performant sans être rationnel (il optimise un objectif mal posé).
- **Simulation / duplication.** Simuler la digestion n'est pas digérer ; simuler la compréhension n'est pas comprendre. La distinction est décisive dans le débat sur la chambre chinoise.
- **Syntaxe / sémantique.** La première est la forme des symboles, la seconde leur contenu. L'IA symbolique opère sur la première et prétend produire la seconde.
- **Symbolique / connexionnisme.** Le premier représente explicitement, le second apprend statistiquement. Les systèmes contemporains combinent les deux (apprentissage profond + outils symboliques).
- **Apprentissage / programmation.** Programmer, c'est écrire des règles ; apprendre, c'est ajuster des paramètres à partir de données. La seconde approche déplace le contrôle du concepteur vers le corpus.
- **IA étroite / AGI.** L'AGI est une hypothèse, non une réalisation ; il faut éviter de traiter un programme spécialisé comme s'il annonçait une intelligence générale.
- **Outil / agent.** Un outil est utilisé ; un agent agit. La frontière est au cœur des débats sur l'autonomie des systèmes et la responsabilité.

## 5. Œuvres et passages localisés

- [[Auteurs/Alan Turing|Turing]], « Computing Machinery and Intelligence », *Mind*, vol. 59, n° 236 (1950) : le jeu de l'imitation et les neuf objections.
- John McCarthy, Marvin Minsky, Nathaniel Rochester et Claude Shannon, proposition de recherche de Dartmouth (1955) et conférence de l'été 1956 ⚠️.
- [[Auteurs/Searle|Searle]], « Minds, Brains, and Programs », *Behavioral and Brain Sciences*, 3/3 (1980) : la chambre chinoise, IA faible / IA forte.
- Ned Block, « Psychologism and Behaviorism » (1981) : l'argument de Blockhead.
- Rosenblatt, « The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain » (1958).
- Newell et Simon, « Computer Science as Empirical Inquiry: Symbols and Search » (1976) : l'hypothèse du système de symboles physiques.
- [[Auteurs/Fodor|Fodor]] et Pylyshyn, sur la systématicité et la critique du connexionnisme (années 1980 ⚠️).
- [[Auteurs/Nick Bostrom|Bostrom]], *Superintelligence* (2014) : risques, alignement, problème du contrôle.
- [[Auteurs/Shoshana Zuboff|Zuboff]], *The Age of Surveillance Capitalism* (2019) : algorithmes et pouvoir.

## 6. Objections et controverses

1. **Le test est un test de tromperie.** Réussir le jeu de l'imitation, c'est produire des réponses indiscernables, donc manipuler des attentes humaines. Un système peut y exceller sans rien comprendre, et les modèles de langage contemporains ont rendu cette objection intuitive.
2. **Le fossé de l'incarnation.** Un système sans corps, sans perception active, sans histoire et sans vulnérabilité n'a peut-être pas de monde ; il manipule des traces de monde. La critique phénoménologique et énactive oppose à la computation l'**être-au-monde**.
3. **L'opacité.** Les systèmes statistiques produisent des décisions non explicables, ce qui pose des problèmes de justice : comment contester un refus de crédit ou un diagnostic dont on ne connaît pas les raisons ?
4. **Le biais.** Un système apprend les régularités de ses données, y compris les discriminations. L'IA ne crée pas le biais, elle l'automatise et le légitime par l'apparence de la neutralité technique.
5. **Le travail.** L'automatisation déplace et fragmente les tâches ; elle ne supprime pas seulement des emplois, elle reconfigure l'organisation, la surveillance et la qualification.
6. **La responsabilité.** Quand plusieurs acteurs contribuent à un système, la faute se disperse. Le « responsibility gap » est un problème juridique et moral, non un accident technique.
7. **La concentration de pouvoir.** La puissance de calcul, les données et les modèles sont concentrés entre quelques acteurs ; l'IA est aussi une infrastructure politique, avec des effets de dépendance et de colonisation.
8. **L'anthropomorphisme.** Prêter aux machines des intentions, des croyances ou des désirs est une projection ; elle est entretenue par le design et par le langage (« l'IA pense », « l'IA veut »). La critique du vocabulaire est un préalable à toute analyse.
9. **La question de la fin.** L'AGI et la « singularité » sont des spéculations ; les traiter comme des échéances probables relève parfois de la prophétie, et la prophétie oriente les investissements et les politiques.

## 7. Réseau

[[Notions/Technique|Technique]] · [[Notions/Science|Science]] · [[Notions/Conscience|Conscience]] · [[Notions/Langage|Langage]] · [[Notions/Vérité|Vérité]] · [[Concepts/Information|Information]] · [[Concepts/Cybernétique|Cybernétique]] · [[Concepts/Intentionnalité|Intentionnalité]] · [[Concepts/Conscience phénoménale|Conscience phénoménale]] · [[Concepts/Automatisation|Automatisation]] · [[Concepts/Rationalité limitée|Rationalité limitée]] · [[Repères/Nature - Culture|Nature - Culture]] · [[Repères/Continu - Discontinu|Continu - Discontinu]]

[[Auteurs/Alan Turing|Alan Turing]] · [[Auteurs/Searle|Searle]] · [[Auteurs/Block|Block]] · [[Auteurs/Fodor|Fodor]] · [[Auteurs/Dennett|Dennett]] · [[Auteurs/Nick Bostrom|Nick Bostrom]] · [[Auteurs/Herbert Simon|Herbert Simon]] · [[Auteurs/Norbert Wiener|Norbert Wiener]] · [[Auteurs/Heidegger|Heidegger]] · [[Auteurs/Merleau-Ponty|Merleau-Ponty]]
