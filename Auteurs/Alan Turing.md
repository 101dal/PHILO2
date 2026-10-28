---
type: auteur
tags: [intelligence artificielle, logique, machine]
---

# Alan Turing (1912–1954)

## Fiche d'identité

Mathématicien et logicien britannique, né à Londres en 1912, mort à Wilmslow en 1954. Formation à Cambridge (King's College), puis doctorat à Princeton sous la direction d'Alonzo Church (1938). Pendant la guerre, il travaille à Bletchley Park au déchiffrement des communications allemandes chiffrées par la machine Enigma ; cette expérience de l'ingénierie cryptographique nourrit sa réflexion sur les machines à calculer. Après la guerre, il participe à la conception des premiers ordinateurs britanniques (rapport sur l'ACE au National Physical Laboratory, puis la machine de Manchester à partir de 1948). Il se suicide en 1954, deux ans après une condamnation pour homosexualité — *gross indecency* dans le droit anglais de l'époque — qui l'avait contraint à un traitement hormonal — épisode dont la réhabilitation posthume (excuses officielles en 2009, grâce royale en 2013) a durablement marqué la réception de son œuvre ⚠️ (dates à vérifier avant citation).

Trois textes commandent sa place dans une réflexion sur la technique. *On Computable Numbers, with an Application to the Entscheidungsproblem* (1936-1937) fonde la théorie de la calculabilité et, avec elle, l'idée de **machine universelle**. *Computing Machinery and Intelligence* (*Mind*, 1950) pose la question de l'intelligence machinique et invente le **jeu de l'imitation**. *The Chemical Basis of Morphogenesis* (1952) applique la modélisation mathématique à la formation des formes vivantes, et montre que le même geste formel peut traverser le calcul et la biologie.

**Problème directeur** : qu'est-ce qu'une machine peut faire, et qu'est-ce que cela nous dit de ce que nous appelons « penser » ? Turing ne répond pas par une définition de la pensée, mais par une transformation de la question : au lieu de demander ce qu'est l'intelligence, il demande à quelles **conditions observables** on l'attribuerait à une machine. Ce déplacement opérationnel est sa thèse philosophique majeure — et la source de toutes les objections qui le visent.

*Cf. [[Notions/Technique|Technique]], [[Notions/Vérité|Vérité]], [[Notions/Conscience|Conscience]]*

---

## 1. Situation : le problème de la décision et la machine

Le contexte immédiat est le **programme de Hilbert**. Celui-ci avait posé, au tournant du siècle, la question de la **décidabilité** : existe-t-il une procédure mécanique qui, pour toute formule du calcul des prédicats, dise en un nombre fini d'étapes si elle est valide ? Le *Entscheidungsproblem* est la forme logique d'une question plus large : peut-on mécaniser le raisonnement ?

Deux résultats préparent Turing. Gödel a montré en 1931 que tout système formel assez puissant pour exprimer l'arithmétique contient des propositions indécidables et ne peut prouver sa propre consistance ; la mécanisation de la preuve se heurte donc à une limite interne. Church a proposé en 1936, par le lambda-calcul, une définition de la calculabilité et une réponse négative au problème de la décision. Turing, ignorant ces travaux, formule la même réponse par un autre chemin — et son chemin est décisif, parce qu'il passe par une **machine imaginée** plutôt que par un formalisme d'écriture.

**Adversaires et interlocuteurs.** Le behaviorisme psychologique (Watson) fournit à Turing un vocabulaire de l'observable, mais aussi un repoussoir : il ne s'agit pas de nier la vie mentale, il s'agit de savoir ce qu'on peut en **constater**. Le intuitionnisme de Brouwer, hostile au tiers exclu et à la mécanisation du raisonnement mathématique, est l'arrière-plan du débat sur la nature de l'évidence. Enfin les théoriciens de l'information et les ingénieurs des calculateurs (von Neumann, Shannon) fournissent le milieu technique dans lequel la machine de Turing devient un programme de construction.

**Le geste propre de Turing.** Il ne part pas de l'homme pour descendre vers la machine, ni de la machine pour réduire l'homme : il part de l'**activité de calcul** telle qu'elle est effectivement pratiquée par un être humain — un « calculateur » qui suit des règles écrites, écrit des chiffres sur du papier, revient en arrière, s'arrête — et il en donne un modèle abstrait. La machine de Turing est la formalisation d'une **pratique**, non la réduction d'une essence.

*Cf. [[Auteurs/Descartes|Descartes]], [[Notions/Science|Science]], [[Concepts/Logos|Logos]]*

---

## 2. La machine de Turing : formaliser l'effectivité

**Formulation.** Une machine de Turing est un dispositif abstrait composé (a) d'un **ruban** infini divisé en cases, (b) d'une **tête** qui lit et écrit un symbole par case et se déplace d'une case à la fois, (c) d'un ensemble fini d'**états internes**, et (d) d'une **table de transition** qui, pour chaque couple (état, symbole lu), prescrit une écriture, un déplacement et un nouvel état. Rien de plus. Aucune horloge, aucune mémoire physique, aucune intuition.

**Problème.** Comment définir rigoureusement ce que signifie « calculer » sans présupposer la notion même de calcul ? La réponse consiste à décomposer l'acte de calcul en opérations élémentaires, finies, explicitement spécifiées, et à montrer qu'un dispositif régi par une table finie suffit à les enchaîner.

**Argument central : la machine universelle.** Turing montre qu'il existe une machine particulière, la **machine universelle**, capable de simuler n'importe quelle autre machine de Turing : il suffit de lui donner sur son ruban la description codée de la machine à simuler. Autrement dit, il n'est pas nécessaire de construire une machine différente pour chaque tâche : une seule machine **programmable** peut les exécuter toutes. C'est le concept logique de l'ordinateur à programme enregistré — bien avant sa réalisation technique.

**Conséquence logique.** Cette universalité permet la **preuve d'indécidabilité** : en codant les machines par des nombres, on peut construire une machine qui, appliquée à sa propre description, se comporte de manière contradictoire si l'on suppose un procédé général de décision. Il n'existe donc pas de procédure mécanique qui décide, pour toute machine et toute entrée, si elle s'arrête. Le problème de la décision de Hilbert reçoit une réponse négative.

**Distinctions.** (a) *Machine abstraite* et *machine physique* : la machine de Turing n'est pas un objet, c'est un modèle ; son ruban infini est une idéalisation. (b) *Calculable* et *effectif* : « effectif » désigne ce qu'un être humain peut faire en suivant des règles ; « calculable » désigne ce qu'une machine de Turing peut faire ; la thèse de Church-Turing affirme l'équivalence des deux. (c) *Indécidable* et *faux* : une proposition indécidable n'est pas fausse ; elle échappe à la procédure. (d) *Limite de la machine* et *limite de la pensée* : la première ne prouve pas la seconde.

**Objection.** La machine de Turing suppose un ruban infini et un temps infini : aucun dispositif réel ne satisfait ces conditions. *Réponse* : il s'agit d'une idéalisation mathématique, comme le point matériel en physique ; elle isole la structure de l'effectivité, indépendamment des bornes contingentes. *Réplique* : cette idéalisation pourrait manquer précisément ce qui fait la spécificité de la pensée réelle — le temps, le corps, l'erreur.

*Cf. [[Concepts/Loi scientifique|Loi scientifique]], [[Notions/Vérité|Vérité]], [[Repères/Continu - Discontinu|Continu - Discontinu]]*

---

## 3. La thèse de Church-Turing : statut et portée

**Formulation.** La thèse affirme que toute fonction « effectivement calculable » — c'est-à-dire calculable par un être humain suivant une procédure finie et mécanique — est calculable par une machine de Turing. Elle identifie donc la classe des procédures intuitivement effectives et la classe des fonctions Turing-calculables.

**Problème.** Une thèse n'est pas un théorème : on ne peut pas démontrer l'équivalence entre une notion formelle et une notion **intuitive**, puisqu'il n'existe pas de définition formelle de l'intuitif. La thèse est donc **indémontrable** au sens strict ; elle est soutenue par la convergence de formalisations indépendantes (lambda-calcul de Church, fonctions récursives de Gödel-Herbrand, machines de Turing, systèmes de Post), qui toutes délimitent la même classe.

**Argument.** Si des voies aussi différentes aboutissent à la même classe de fonctions, l'hypothèse que cette classe capture bien l'effectivité est raisonnable. C'est un argument de **robustesse**, non de preuve. Turing lui-même y ajoute un argument quasi anthropologique : toute opération qu'un calculateur humain peut accomplir en suivant des règles se laisse décomposer en opérations élémentaires du type de celles de sa machine.

**Distinctions cruciales.** (a) La thèse concerne le **calcul effectif**, non la pensée en général : elle ne dit pas que tout ce que fait l'esprit est calculable. (b) Elle ne dit pas que l'esprit **est** une machine ; elle dit que ce qui est calculable l'est par une machine. Le pas supplémentaire — « penser, c'est calculer » — est une thèse philosophique distincte, souvent appelée « thèse de l'esprit-machine », et elle n'est pas contenue dans Church-Turing. (c) Elle ne dit rien de la **conscience** : un système peut calculer sans éprouver.

**Conséquence.** La thèse fonde l'informatique théorique comme science de ce qui est mécanisable, et en même temps elle en fixe la frontière : il y a de l'indécidable, de l'incalculable, de l'incompressible. Elle est donc à la fois un programme de puissance et une théorie de la limite. C'est cette dualité qui fait sa valeur philosophique.

**Objection.** La thèse est-elle vraie ou conventionnelle ? Si elle est indémontrable, elle pourrait n'être qu'une définition déguisée de « calculable ». *Réponse* : elle n'est pas arbitraire, car elle exclut des procédures que l'on pourrait imaginer (oracles, hypercalculs) et parce qu'elle a des conséquences empiriques. ⚠️ Le débat sur les « hypercalculs » (machines plus puissantes qu'une machine de Turing) est technique ; ne pas l'invoquer sans référence précise.

*Cf. [[Concepts/Démarcation|Démarcation]], [[Notions/Vérité|Vérité]], [[Auteurs/Wittgenstein|Wittgenstein]]*

---

## 4. Le jeu de l'imitation : remplacer la question

**Formulation.** L'article de 1950 s'ouvre sur la question de savoir si les machines peuvent penser, et la déclare mal posée. Turing propose de la remplacer par un **jeu** : un interrogateur dialogue par écrit avec deux interlocuteurs invisibles, un homme et une femme ; il doit déterminer lequel est la femme. On remplace ensuite la femme par une machine. Si l'interrogateur ne peut pas distinguer la machine de l'humain, on dira que la machine a réussi le test.

**Problème.** Pourquoi ce détour ? Parce que « penser » n'a pas de définition consensuelle, et parce que toute définition proposée serait contestée. Le jeu fournit un **critère opérationnel** : au lieu de disputer sur l'essence, on observe une performance. Turing ne dit pas que la machine pense ; il dit qu'on n'aura pas de raison de lui refuser l'attribution si elle se comporte de manière indiscernable.

**Distinctions.** (a) *Remplacer* la question et *répondre* à la question : Turing choisit le remplacement, ce qui est à la fois une manœuvre et une thèse. (b) *Imitation* et *simulation* : la machine n'a pas besoin d'être comme l'homme, elle doit produire les mêmes effets observables. (c) *Indiscernabilité* et *identité* : le test établit la première, non la seconde. (d) *Intelligence* et *conscience* : le test porte sur la première, laisse la seconde hors champ.

**Argument.** Nous n'avons accès aux esprits d'autrui que par leurs manifestations — parole, conduite, expression. Si nous attribuons une intelligence à un homme sur la base de sa conversation, nous devons, pour être cohérents, l'attribuer à une machine qui produit la même conversation. Refuser ce transfert, c'est appliquer deux critères différents au même type de preuve.

**Conséquence.** Le test déplace l'intelligence du domaine de l'essence vers celui de la **performance observable**. Il rend la question techniquement traitable, et c'est pourquoi il a été si fécond — et si contesté : il semble admettre comme intelligence ce qui n'est que **feinte** d'intelligence.

**Objection majeure.** L'interrogateur peut être trompé ; un programme peut imiter sans comprendre. *Réponse* de Turing : c'est vrai de l'homme aussi ; nous pouvons être trompés par un imposteur humain, et nous ne disposons d'aucun accès direct à l'esprit d'autrui. *Réplique* : la différence est que l'homme possède une vie mentale, et que le test, en la mettant entre parenthèses, manque précisément ce qu'il prétend tester. C'est l'objection de la chambre chinoise de Searle, formulée plus tard.

*Cf. [[Notions/Conscience|Conscience]], [[Concepts/Intentionnalité|Intentionnalité]], [[Auteurs/Searle|Searle]]*

---

## 5. Les objections et leurs réponses

Turing consacre la seconde moitié de 1950 à un catalogue d'objections, qu'il réfute une à une. Ce catalogue est un document philosophique de premier ordre, parce qu'il anticipe la plupart des débats ultérieurs.

**L'objection théologique.** Dieu a donné une âme immortelle à l'homme seul. *Réponse* : elle rend la question insoluble et n'autorise aucune conclusion sur les capacités ; de plus, elle limite arbitrairement la puissance divine. L'argument est faible, et Turing le traite avec ironie.

**L'objection de la tête dans le sable.** L'idée que les machines pensent est trop désagréable pour être vraie. *Réponse* : c'est un argument psychologique, non logique ; il faut le reconnaître comme tel.

**L'objection mathématique (Gödel).** Les théorèmes d'incomplétude montrent qu'un système formel ne peut pas tout prouver ; or l'esprit humain, lui, voit la vérité de propositions que le système ne peut pas démontrer. *Réponse* : on ne sait pas si l'esprit humain est exempt de limitations analogues ; et l'on peut construire des machines qui reconnaissent leurs limites. ⚠️ La réponse de Turing est souvent jugée insuffisante ; le débat Gödel / Lucas / Penrose est complexe.

**L'objection de la conscience.** Une machine ne pense pas tant qu'elle n'éprouve rien : elle peut écrire un sonnet, mais elle ne sait pas qu'elle l'écrit. *Réponse* : nous n'avons aucun moyen de vérifier la conscience d'autrui ; refuser la conscience à la machine sur la seule base de sa constitution, c'est du **solipsisme** appliqué à un seul cas. Le seul critère disponible est la conduite, et il faut s'y tenir — sous peine d'exiger de la machine une preuve que personne ne peut fournir pour soi-même.

**L'objection de Lady Lovelace.** La machine ne peut rien créer : elle ne fait qu'exécuter ce que le programmeur a mis en elle. *Réponse* : la machine peut produire des résultats que son programmateur ne pouvait pas prévoir ; l'apprentissage et l'exploration combinatoire produisent de la nouveauté. *Réplique* : cette nouveauté est-elle une création, ou une conséquence imprévue de règles ? Le débat reste ouvert.

**Les objections de détail** — la machine ne peut pas faire d'erreur, ne peut pas tomber amoureuse, ne peut pas apprécier les fraises — sont traitées comme des arguments de **handicap** : rien n'interdit de programmer une machine pour se tromper, pour simuler l'émotion, etc. Turing les juge faibles, et il a raison de les juger ainsi : elles confondent la liste contingente des traits humains avec la définition de l'intelligence.

**L'objection de la continuité.** Le système nerveux est continu, la machine discrète. *Réponse* : une machine discrète peut approximer un système continu aussi finement que nécessaire.

**L'objection de l'informalité.** On ne peut pas réduire la conduite humaine à des règles. *Réponse* : on ne connaît pas toutes les règles, ce qui ne prouve pas qu'il n'y en ait pas.

*Cf. [[Concepts/Qualia|Qualia]], [[Repères/Expliquer - Comprendre|Expliquer - Comprendre]]* — l'objection de Penrose n'a pas de fiche dédiée dans le vault.

---

## 6. La machine-enfant : apprendre plutôt que programmer

**Formulation.** Vers la fin de 1950, Turing propose une stratégie : plutôt que de programmer une machine pour simuler l'esprit **adulte**, programmons une machine qui simule l'esprit d'un **enfant**, puis **éduquons-la**. L'apprentissage se ferait par récompenses et punitions, par essais et erreurs, par constitution progressive d'un répertoire de conduites.

**Problème.** Programmer directement l'intelligence adulte est impossible : on ne sait pas énumérer les règles. Mais on sait comment un enfant apprend — imparfaitement, par interaction. D'où l'idée que l'intelligence n'est pas un programme à écrire, mais un **processus à cultiver**.

**Argument.** La machine-enfant part d'une structure relativement simple et d'une plasticité ; l'éducation lui fournit les données et les corrections. Ce dispositif évite l'écueil de l'innéisme programmatique (tout est déjà écrit) et celui de la tabula rasa (rien n'est structuré). Il anticipe l'idée d'un **système apprenant** dont les performances dépendent de l'environnement et de l'expérience.

**Conséquence.** L'intelligence artificielle devient une entreprise **génétique** plutôt que déductive : on ne déduit pas l'esprit, on le fait pousser. C'est le programme de l'apprentissage automatique, dont les réalisations contemporaines — réseaux de neurones, apprentissage par renforcement — reprennent, avec d'autres moyens, l'intuition de Turing.

**Objection.** Une machine éduquée reste dépendante de son éducateur : elle hérite de ses biais, de ses valeurs, de ses limites. *Réponse* : c'est vrai aussi de l'éducation humaine. *Réplique* : précisément — mais alors la question de l'intelligence machinique devient une question **politique** : qui éduque, selon quelles normes, et avec quel contrôle ? Turing ne la pose pas.

*Cf. [[Notions/Travail|Travail]], [[Concepts/Habitus|Habitus]], [[Auteurs/Dennett|Dennett]]*

---

## 7. Turing et la technique : l'outil devenu objet de pensée

**Formulation.** La machine de Turing n'est pas un outil : c'est un **objet théorique** qui permet de penser tous les outils de calcul possibles. Elle ne sert pas à calculer plus vite ; elle sert à déterminer ce qui est calculable. Le geste est caractéristique de la technique moderne : il ne s'agit plus de fabriquer un instrument, mais de construire un **modèle formel** de l'activité instrumentale elle-même.

**Problème.** Quel rapport entre cette abstraction et les machines réelles ? Turing a été aussi un ingénieur — Bletchley, l'ACE, Manchester — et il savait que la machine physique est une approximation bruyante du modèle. La question est de savoir si le modèle **épuise** la machine réelle, ou s'il en isole seulement la structure.

**Distinctions.** (a) *Machine logique* et *machine matérielle* : la première définit une classe de fonctions, la seconde un dispositif historique. (b) *Programme* et *programmation* : le programme est une description, la programmation une pratique sociale. (c) *Simulation* et *réalisation* : simuler un calcul n'est pas produire un effet physique ; mais tout calcul peut être réalisé par un dispositif physique approprié.

**Argument.** L'universalité de la machine de Turing montre que la **forme** du calcul est indépendante de son **support**. C'est pourquoi la même structure peut être réalisée par des relais, des transistors ou des neurones. Cette thèse de l'indépendance du support est le cœur de la philosophie fonctionnaliste de l'esprit, qui se développera après Turing.

**Conséquence.** La technique n'est plus seulement un moyen d'agir sur le monde ; elle devient un moyen de **reproduire l'activité de connaître**. C'est le seuil où la technique cesse d'être instrumentale au sens strict : l'objet technique ne prolonge plus un organe, il simule une fonction. On comprend pourquoi la machine de Turing a été vécue à la fois comme une promesse et comme une menace anthropologique.

**Objection.** Cette indépendance du support est peut-être une illusion : la signification d'un calcul dépend du contexte, du corps, de l'histoire. *Réplique* : c'est l'objection de Searle et de Dreyfus ; elle ne réfute pas la thèse de Turing, elle en limite la portée anthropologique.

*Cf. [[Notions/Technique|Technique]], [[Auteurs/Simondon|Simondon]]* — la distinction outil / machine n'a pas de fiche Repères dédiée.

---

## 8. La morphogenèse : le formel et le vivant

**Formulation.** En 1952, Turing publie un article de biologie mathématique sur la **morphogenèse** : la formation des motifs et des formes chez les organismes. Il propose un modèle de **réaction-diffusion** : deux substances chimiques (un activateur et un inhibiteur) diffusent à des vitesses différentes et réagissent localement ; une instabilité peut alors briser la symétrie d'une distribution homogène et produire des motifs réguliers — taches, rayures, spirales.

**Problème.** Comment une forme organisée peut-elle émerger d'un milieu initialement homogène, sans plan préalable, sans architecte, sans gradient directeur ? C'est le problème classique de l'embryologie, et Turing y apporte une réponse **auto-organisationnelle** : la forme résulte de la dynamique du système, non d'un modèle imposé de l'extérieur.

**Argument.** Les équations montrent qu'un état uniforme peut devenir instable pour certaines valeurs des paramètres, et qu'une structure spatiale périodique apparaît alors spontanément. La démonstration est mathématique, mais elle prétend décrire un mécanisme physique réel : la chimie fournit le support, les équations fournissent la forme.

**Conséquence philosophique.** Le vivant n'est pas exclu de l'explication mécanique : sa forme peut être comprise comme un effet de dynamiques physico-chimiques. Mais la réciproque n'est pas vraie — le fait qu'un modèle produise un motif ne prouve pas que la nature utilise ce modèle. C'est la distinction entre **simulation** et **explication causale**, qui restera au centre des débats sur la modélisation.

**Objection.** Les motifs de Turing sont idéalisés ; les organismes réels sont bien plus complexes, et l'observation a longtemps manqué de preuves directes de mécanismes de réaction-diffusion. ⚠️ L'article a eu une postérité importante en biologie du développement, mais son statut empirique exact demande vérification.

*Cf. [[Notions/Nature|Nature]], [[Repères/Forme - Fond|Forme - Fond]], [[Repères/Continu - Discontinu|Continu - Discontinu]]*

---

## 9. Œuvres et postérité

- *On Computable Numbers, with an Application to the Entscheidungsproblem* (1936-1937) : machine de Turing, universalité, indécidabilité. Le texte fondateur.
- *Systems of Logic Based on Ordinals* (thèse, 1938) : introduction des machines « à oracle », qui anticipent la hiérarchie des degrés de calculabilité.
- *Computing Machinery and Intelligence* (*Mind*, 1950) : jeu de l'imitation, catalogue des objections, machine-enfant. Le texte philosophiquement le plus lu.
- *Intelligent Machinery* (rapport, 1948) et *Intelligent Machinery, A Heretical Theory* (1951) : textes moins connus, où Turing envisage explicitement la possibilité que les machines dépassent les hommes ⚠️ (statut éditorial à vérifier).
- *The Chemical Basis of Morphogenesis* (1952) : modèle de réaction-diffusion.

**Postérité.** Le jeu de l'imitation est devenu le « test de Turing » — dénomination postérieure à Turing ⚠️ — et un lieu commun médiatique. La machine de Turing est devenue le modèle canonique du calcul ; la thèse de Church-Turing, un axiome de l'informatique théorique. La machine-enfant a inspiré l'apprentissage automatique. La morphogenèse a fécondé la biologie mathématique. Mais la postérité a aussi **déformé** : on a fait de Turing le prophète de l'IA triomphante, alors qu'il était un logicien soucieux des limites, et l'on a oublié que son test était un **substitut** à une question métaphysique, non une définition de l'intelligence.

*Cf. [[Auteurs/Dennett|Dennett]], [[Auteurs/Searle|Searle]], [[Concepts/Automatisation|Automatisation]]*

---

## 10. Objections contemporaines

**1. La chambre chinoise (Searle).** Objection : un système peut manipuler des symboles selon des règles sans comprendre leur sens ; la syntaxe ne suffit pas à la sémantique. *Réponse* : le test ne prétend pas établir la compréhension, seulement l'indiscernabilité comportementale. *Réplique* : c'est précisément le problème — le test mesure la **simulation** de l'intelligence, non l'intelligence.

**2. Le behavioural bias.** Objection : Turing réduit l'intelligence à la conduite observable, ce qui est une pétition de principe behavioriste. *Réponse* : il ne nie pas la vie mentale ; il constate qu'on n'y a pas accès. *Réplique* : l'absence d'accès direct ne justifie pas l'indifférence à la différence entre feindre et éprouver.

**3. L'anthropocentrisme.** Objection : le test compare la machine à l'homme, et juge l'intelligence à l'aune d'une performance humaine particulière (conversation écrite en anglais). *Réplique* : il existe des intelligences non humaines ; le test les manque.

**4. Le test est daté.** Objection : les programmes contemporains trichent, ou échouent sur des questions de sens commun ; le test est un rituel médiatique plus qu'un critère scientifique. ⚠️ Les résultats des concours de type « prix Loebner » sont contestés ; ne pas les citer sans source.

**5. La question de la conscience reste intacte.** Objection : rien dans l'œuvre de Turing ne permet de décider si une machine éprouve quelque chose. *Réponse* : c'est vrai, et Turing l'assume — il déplace la question, il ne la résout pas. C'est peut-être l'honnêteté de sa position, et sa limite.

---

## 11. Réseau

- **Notions** : [[Notions/Technique|Technique]] (la machine comme modèle formel de l'activité) · [[Notions/Conscience|Conscience]] (l'expérience mise entre parenthèses) · [[Notions/Vérité|Vérité]] (indécidabilité, effectivité) · [[Notions/Science|Science]] (statut de la thèse de Church-Turing) · [[Notions/Nature|Nature]] (morphogenèse, vivant et modèle).
- **Auteurs** : [[Auteurs/Descartes|Descartes]] (animal-machine, dualisme : la comparaison inévitable) · [[Auteurs/Searle|Searle]] (chambre chinoise) · [[Auteurs/Dennett|Dennett]] (posture intentionnelle, darwinisme algorithmique) · [[Auteurs/Wittgenstein|Wittgenstein]] (jeux de langage, critique de la règle privée) · [[Auteurs/Simondon|Simondon]] (genèse de l'objet technique) · [[Auteurs/Husserl|Husserl]] (intentionnalité, sens vécu) · [[Auteurs/Kant|Kant]] (jugement, finalité).
- **Concepts** : [[Concepts/Intentionnalité|Intentionnalité]] · [[Concepts/Qualia|Qualia]] · [[Concepts/Automatisation|Automatisation]] · [[Concepts/Loi scientifique|Loi scientifique]] · [[Concepts/Démarcation|Démarcation]].
- **Repères** : [[Repères/Continu - Discontinu|Continu - Discontinu]] · [[Repères/Expliquer - Comprendre|Expliquer - Comprendre]] · [[Repères/Sujet - Objet|Sujet - Objet]] · [[Repères/Théorie - Expérience|Théorie - Expérience]].
- **Œuvres** : pas de fiche Œuvres dans le vault pour les textes de Turing.

⚠️ **Points à vérifier** : la datation exacte de la rédaction et de la publication de 1936 ; le statut éditorial des textes de 1948 et 1951 ; l'origine de l'expression « test de Turing » ; les références précises aux objections de Gödel et de Penrose.
